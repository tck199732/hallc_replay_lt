#!/usr/bin/env python3
import json
import pathlib
from collections import OrderedDict
import re
from typing import Any
from inspect import cleandoc
import math

PWD = pathlib.Path(__file__).parent.resolve()
ROOT_DIR = PWD.parent.parent.resolve()

################################################################################################
hms_offsets = {
    "delta_offset": 0.0,  # %
    "theta_offset": 0.0,  # rad
    "phi_offset": 0.0,  # rad
    "pcentral_offset": 0.0,  # %
    "thetacentral_offset": 0.0,  # rad
    "oopcentral_offset": 0.0,  # rad
}

shms_offsets = {
    "delta_offset": 0.0,  # %
    "theta_offset": 0.0,  # rad
    "phi_offset": 0.0,  # rad
    "pcentral_offset": 0.0,  # %
    "thetacentral_offset": 0.0,  # rad
    "oopcentral_offset": 0.0,  # rad
}

nominal_ebeams = [10585.37, 8208.83, 6190.09, 4933.00, 3835.00]
ebeam_offsets = [0, 0, 0, 0, 0]

tag = "NoOffsets"

################################################################################################


def main():

    heep_lists = load_json(PWD / "heep/run_list.json")
    production_lists = load_json(PWD / "production/run_list.json")
    hms_lists = load_json(PWD / "sieve/hms.json")
    shms_lists = load_json(PWD / "sieve/shms.json")

    all_runs = []
    for list_ in [heep_lists, production_lists, hms_lists, shms_lists]:
        for key in list_.keys():
            all_runs.extend(list_[key]["data_runs"])
            all_runs.extend(list_[key].get("dummy_runs", []))

    all_runs = list(map(int, all_runs))

    original_dbase = ROOT_DIR / "DBASE/COIN/standard_KaonLT.database"
    dbase = load_dbase(original_dbase)
    missing_runs = sorted(set(all_runs) - dbase.keys())
    if missing_runs:
        raise ValueError(f"Runs missing from {original_dbase}: {missing_runs}")

    hms_flag_file = create_flags_param(
        ROOT_DIR / f"PARAM/HMS/GEN/KaonLT_PARAM/hmsflags_{tag}.param",
        hms=True,
        **hms_offsets,
    )
    shms_flag_file = create_flags_param(
        ROOT_DIR / f"PARAM/SHMS/GEN/KaonLT_PARAM/shmsflags_{tag}.param",
        hms=False,
        **shms_offsets,
    )

    kine_file = ROOT_DIR / "DBASE/COIN/DB_KaonLT/standard_OfflineKaonLT.kinematics"
    kine_old = parse_kinematics_file(kine_file)
    kine_out = create_kinematics_file(
        kine_old,
        requested_runs=all_runs,
        kine_out=kine_file.parent
        / kine_file.name.replace(".kinematics", f"_{tag}.kinematics"),
        nominal_ebeams=nominal_ebeams,
        ebeam_offsets=ebeam_offsets,
    )

    new_dbase = {}
    for run, info in dbase.items():
        run = int(run)
        if run not in all_runs:
            continue

        print(f"Run {run}:")
        print(f"  Param file: {info['g_ctp_parm_filename']}")
        print(f"  Kinematics file: {info['g_ctp_kinematics_filename']}")

        param_file = ROOT_DIR / info["g_ctp_parm_filename"]
        kine_file_ = ROOT_DIR / info["g_ctp_kinematics_filename"]

        # it turns out everything is using the same kinematics file
        if kine_file != kine_file_:
            raise ValueError(
                f"Expected the kinematics file to be {kine_file}, but got {kine_file_} for run {run}"
            )

        param_out = (
            param_file.parent.parent / f"KaonLT_Calib_{tag}" / f"{run:05d}.param"
        )

        new_dbase[run] = {
            "g_ctp_parm_filename": str(param_out.relative_to(ROOT_DIR)),
            "g_ctp_kinematics_filename": str(kine_out.relative_to(ROOT_DIR)),
        }

        print(f"  New param file: {param_out}")
        print(f"  New kinematics file: {kine_out}")

        # overwriting the param file with the new flag file
        param_out.parent.mkdir(parents=True, exist_ok=True)
        param_content = open(param_file, "r").readlines()
        with open(param_out, "w") as f:
            for l in param_content:
                if l.startswith(";"):
                    continue
                if "PARAM/HMS/GEN/KaonLT_PARAM/hmsflags" in l:
                    l_ = f'#include "{hms_flag_file.relative_to(ROOT_DIR)}"\n'
                    l = l_
                elif "PARAM/SHMS/GEN/KaonLT_PARAM/shmsflags" in l:
                    l_ = f'#include "{shms_flag_file.relative_to(ROOT_DIR)}"\n'
                    l = l_
                f.write(l)

    write_dbase(new_dbase, ROOT_DIR / f"DBASE/COIN/standard_KaonLT_{tag}.database")

    with open(ROOT_DIR / f"DBASE/COIN/DB_KaonLT/KaonLT_Calib_{tag}/.gitignore", "w") as f:
        f.write("*\n")


def load_json(fname: pathlib.Path) -> OrderedDict[str, Any]:
    """Load a JSON file into an ordered dictionary.

    Parameters
    ----------
    fname
        Path to the JSON file.

    Returns
    -------
    OrderedDict[str, Any]
        Parsed JSON content preserving object key order.
    """
    fname = pathlib.Path(fname)
    with fname.open("rt") as handle:
        return json.load(handle, object_pairs_hook=OrderedDict)


def load_dbase(fname: pathlib.Path, max_=10000):
    """
    read a dbase file which contains the param and kinematic filename for each run. Return a dictionary with run number as key and a dictionary of param and kinematic filename as value.
    """
    param_dict = {}
    with open(fname, "r") as f:
        content = f.readlines()
        content = [
            line.strip()
            for line in content
            if line.strip() and not line.startswith("#")
        ]
        nlines = len(content)

        if nlines % 3 != 0:
            raise ValueError(
                f"Expected the number of lines in the input file to be a multiple of 3, but got {nlines} lines."
            )

        for iline in range(nlines // 3):
            run_numbers = content[iline * 3]

            low, high = run_numbers.split("-")
            if not (low.strip().isdigit() and high.strip().isdigit()):
                raise ValueError(
                    f"Expected run numbers to be integers, but got '{low}' and '{high}' in line: '{run_numbers}'"
                )

            low, high = int(low.strip()), int(high.strip())
            if low > high:
                raise ValueError(
                    f"Expected the low run number to be less than or equal to the high run number, but got low={low} and high={high} in line: '{run_numbers}'"
                )

            for run_number in range(low, high + 1):
                if run_number in param_dict:
                    raise ValueError(
                        f"Duplicate run number {run_number} found in line: '{run_numbers}'"
                    )

                if run_number > max_:
                    continue

                param_dict[run_number] = {
                    "g_ctp_parm_filename": content[iline * 3 + 1]
                    .split("=")[1]
                    .strip('"')
                    .strip()
                    .strip('"')
                    .strip(),
                    "g_ctp_kinematics_filename": content[iline * 3 + 2]
                    .split("=")[1]
                    .strip('"')
                    .strip()
                    .strip('"')
                    .strip(),
                }

    return param_dict


def write_dbase(dbase: dict, fname: pathlib.Path):
    with open(fname, "w") as f:
        for run, info in dbase.items():
            f.write(f"{run}-{run}\n")
            f.write(f"g_ctp_parm_filename = \"{info['g_ctp_parm_filename']}\"\n")
            f.write(
                f"g_ctp_kinematics_filename = \"{info['g_ctp_kinematics_filename']}\"\n"
            )
            f.write("\n")


def create_flags_param(out: pathlib.Path, hms=True, **kwargs):

    # fix these 3 to 0 unless u know the true original me
    delta_offset = kwargs.get("delta_offset", 0.0)  # %
    theta_offset = kwargs.get("theta_offset", 0.0)  # rad
    phi_offset = kwargs.get("phi_offset", 0.0)  # rad

    # take from heep
    pcentral_offset = kwargs.get("pcentral_offset", 0.0)  # %
    thetacentral_offset = kwargs.get("thetacentral_offset", 0.0)  # rad
    oopcentral_offset = kwargs.get("oopcentral_offset", 0.0)  # rad

    prefix = "h" if hms else "p"
    content = cleandoc(
        f"""
    {prefix}momentum_factor = 0.000 
    {prefix}delta_offset = {delta_offset}
    {prefix}theta_offset = {theta_offset}
    {prefix}phi_offset   = {phi_offset}
    {prefix}cer_debug_adc = 1
    {prefix}pcentral_offset = {pcentral_offset}
    {prefix}thetacentral_offset = {thetacentral_offset}
    {prefix}_oopcentral_offset = {oopcentral_offset}
    """
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w") as f:
        f.write(content)

    return out


def safe_eval(expr):
    # Only allow math functions and constants, no builtins
    allowed_names = {k: getattr(math, k) for k in dir(math) if not k.startswith("__")}
    allowed_names["abs"] = abs
    return eval(expr, {"__builtins__": None}, allowed_names)


def parse_kinematics_file(kine_path: pathlib.Path, max_run_number=10000):
    """
    Reads the stanard_OfflineKaonLT.kinematics file and returns a dictionary with run number as key and a dictionary of kinematics parameters as value. The kinematics file is expected to have the following format:
    3000-3999
    gpbeam = 10.6
    gtargmass_amu = 0.938272
    htheta_lab = 12.5
    ptheta_lab = 12.5
    hpcentral = 2.0
    ppcentral = 2.0
    ppartmass = 0.493677
    hpartmass = 0.493677
    helicity_freq = 300
    HMS_RF_Offset = 0.0
    SHMS_RF_Offset = 0.0
    """

    with open(str(kine_path), "r") as f:
        content = f.readlines()
    content = [
        line.strip() for line in content if line.strip() and not line.startswith("#")
    ]
    result = {}
    idx = 0
    range_re = re.compile(r"^(\d+)\s*-\s*(\d+)$|^(\d+)$")
    param_keys = [
        "gpbeam",
        "gtargmass_amu",
        "htheta_lab",
        "ptheta_lab",
        "hpcentral",
        "ppcentral",
        "ppartmass",
        "hpartmass",
        "helicity_freq",
        "HMS_RF_Offset",
        "SHMS_RF_Offset",
        "eHadCoinTime_Offset",
        "Bunch_Spacing_Override",
    ]
    while idx < len(content):
        line = content[idx]
        match = range_re.match(line)
        if match:
            if match.group(3):
                low = high = int(match.group(3))
            else:
                low, high = int(match.group(1)), int(match.group(2))
            idx += 1
            params = {}
            while idx < len(content) and not range_re.match(content[idx]):
                param_line = content[idx]
                if "=" not in param_line:
                    idx += 1
                    continue
                k, val = param_line.split("=", 1)
                k = k.strip()
                if k not in param_keys:
                    idx += 1
                    continue
                val = val.strip()
                try:
                    params[k] = float(val)
                except ValueError:
                    params[k] = float(safe_eval(val))
                idx += 1
            if params:
                for run in range(low, high + 1):
                    if run <= max_run_number:
                        if run not in result:
                            result[run] = {}
                        result[run].update(params)
        else:
            idx += 1
    return result


def create_kinematics_file(
    kine_old: dict,
    requested_runs: list,
    kine_out: pathlib.Path,
    nominal_ebeams=[10585.37, 8208.83, 6190.09, 4933.00, 3835.00],
    ebeam_offsets=[0, 0, 0, 0, 0],
) -> pathlib.Path:

    content = ""
    for run, kine in kine_old.items():
        if run not in requested_runs:
            continue
        content += f"{run}\n"
        for k, v in kine.items():
            if k == "gpbeam":

                ebeam = v * 1e3
                closest_e = min(nominal_ebeams, key=lambda e: abs(e - ebeam))
                percent_diff = abs((ebeam - closest_e) / closest_e) * 100
                if percent_diff < 0.2:
                    ebeam = closest_e
                else:
                    raise ValueError(
                        f"Beam energy {ebeam} MeV for run {run} is not close to any of the expected beam energies: {nominal_ebeams}. Closest energy is {closest_e} MeV with a percent difference of {percent_diff:.2f}%"
                    )

                v = ebeam * 1e-3

                # apply the beam e offset here
                v = v * (1 + ebeam_offsets[nominal_ebeams.index(closest_e)] / 100)

            content += f"{k} = {v}\n"

        content += "\n"

    with open(kine_out, "w") as f:
        f.write(content)
    return kine_out


if __name__ == "__main__":
    main()
