#!/usr/bin/env python
import csv
import json
import os
import pathlib
import itertools

from datetime import date

###############################################################################################################################################

Q2_W = [
    ("5p5", "3p02"),
    ("4p4", "2p74"),
    ("3p0", "3p14"),
    ("3p0", "2p32"),
    ("2p1", "2p95"),
]

SHMS_EPS = [
    ("left", "low"),
    ("left", "high"),
    ("right", "high"),
    ("center", "high"),
    ("center", "low"),
]

HEEP_SETTINGS = ["10p6", "8p2", "6p2", "4p9", "3p8"]
PROD_SETTINGS = [
    f"Q{q2}_W{w}_{shms}_{eps}"
    for (q2, w), (shms, eps) in itertools.product(Q2_W, SHMS_EPS)
]

################################################################################################################
KAONLT_DIR = pathlib.Path(os.environ["KAONLT_DIR"])
JOB_DIR = pathlib.Path(__file__).resolve().parent
PROD_REPORT_OUTPUT_DIR = (
    KAONLT_DIR / "Replay/REPORT_OUTPUT/Analysis/KaonLT"
)
HEEP_REPORT_OUTPUT_DIR = (
    KAONLT_DIR / "Replay/REPORT_OUTPUT/Analysis/General"
)
################################################################################################################


def main():

    prod_run_dict = load_run_list(JOB_DIR / "production/run_list.json", PROD_SETTINGS)

    output = process(
        prod_run_dict,
        in_dir=PROD_REPORT_OUTPUT_DIR,
    )

    filestem = f"coin_production_coin_efficiency_data_{date.today().isoformat().replace('-', '_')}"

    write_json(output, f"{filestem}.json")
    dict_to_csv(output, f"{filestem}.csv")

    # heep_run_dict = load_run_list(JOB_DIR / "heep/run_list.json", HEEP_SETTINGS)
    # process(
    #     heep_run_dict,
    #     HEEP_REPORT_OUTPUT_DIR,
    #     out_path="heep.json"
    # )


def process(run_dict, in_dir) -> dict:

    runs = list(
        itertools.chain.from_iterable(
            run_list["data_runs"] + run_list["dummy_runs"]
            for run_list in run_dict.values()
        )
    )
    paths = {run: in_dir / f"replay_coin_production_{run}_-1.report" for run in runs}
    for run, path in paths.items():
        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")

    out = {}

    for i, (run, in_path) in enumerate(paths.items()):
        print(f"Processing run {run} with path {in_path}")

        try:
            eff_dict_ = _process_one_run(in_path)
            if int(eff_dict_["Run_Number"]) != int(run):
                raise ValueError(
                    f"Run number mismatch: expected {run}, got {eff_dict_['Run_Number']}"
                )

        except Exception as e:
            print(f"Failed to process run {run} with path {in_path}: {e}")
            eff_dict_ = {}
            continue

        out[run] = eff_dict_

    return out


def _process_one_run(path: pathlib.Path) -> dict:
    """Process one report file and parse required contents into a dictionary."""

    # Field Prefixes -> output key
    required_keys = {
        "KLT_Run_Number": "Run_Number",
        "KLT_Beam_Energy": "Beam_Energy",
        "KLT_(current_cut)_Total_COIN_Triggers": "(current_cut)_Total_COIN_Triggers",
        "KLT_(current_cut)_Total_HMS_EL-REAL_Triggers": "(current_cut)_Total_HMS_EL-REAL_Triggers",
        "KLT_(current_cut)_Total_SHMS_3/4_Triggers": "(current_cut)_Total_SHMS_3/4_Triggers",
        "KLT_Accepted_COIN_Triggers": "Accepted_COIN_Triggers",
        "KLT_Accepted_HMS_Triggers": "Accepted_HMS_Triggers",
        "KLT_Accepted_SHMS_Triggers": "Accepted_SHMS_Triggers",
        "KLT_BCM1_Beam_Cut_Charge": "BCM1_Beam_Cut_Charge",
        "KLT_BCM1_Beam_Cut_Current": "BCM1_Beam_Cut_Current",
        "KLT_BCM1_Charge": "BCM1_Charge",
        "KLT_BCM1_Current": "BCM1_Current",
        "KLT_BCM_Cut_HMS_Run_Length": "BCM_Cut_HMS_Run_Length",
        "KLT_BCM_Cut_SHMS_Run_Length": "BCM_Cut_SHMS_Run_Length",
        "KLT_Target_BoilingCorr" : "Target_BoilingCorr",
        "KLT_Unser_Beam_Cut_Charge" : "Unser_Beam_Cut_Charge",


        "KLT_COIN_CPULT": "COIN_CPULT",
        "KLT_EDTM_Accepted_Triggers": "EDTM_Accepted_Triggers",
        "KLT_HMS_Angle": "HMS_Angle",
        "KLT_HMS_CPULT": "HMS_CPULT",
        "KLT_HMS_Cal_ALL_Elec_Eff": "HMS_Cal_ALL_Elec_Eff",
        "KLT_HMS_Cer_ALL_Elec_Eff": "HMS_Cer_ALL_Elec_Eff",
        "KLT_HMS_Cer_COIN_Elec_Eff": "HMS_Cer_COIN_Elec_Eff",
        "KLT_HMS_Cer_SING_Elec_Eff": "HMS_Cer_SING_Elec_Eff",
        "KLT_HMS_EL-REAL_Trigger_Rate": "HMS_EL-REAL_Trigger_Rate",
        "KLT_HMS_Elec_ALL_TRACK_EFF": "HMS_Elec_ALL_TRACK_EFF",
        "KLT_HMS_Elec_COIN_TRACK_EFF": "HMS_Elec_COIN_TRACK_EFF",
        "KLT_HMS_Elec_SING_TRACK_EFF": "HMS_Elec_SING_TRACK_EFF",
        "KLT_HMS_Hodo_3_of_4_EFF": "HMS_Hodo_3_of_4_EFF",
        "KLT_HMS_Hodo_4_of_4_EFF": "HMS_Hodo_4_of_4_EFF",
        "KLT_HMS_Hodo_Plane_1": "HMS_Hodo_Plane_1",
        "KLT_HMS_Hodo_Plane_2": "HMS_Hodo_Plane_2",
        "KLT_HMS_Hodo_Plane_3": "HMS_Hodo_Plane_3",
        "KLT_HMS_Hodo_Plane_4": "HMS_Hodo_Plane_4",
        "KLT_HMS_Hodo_S1XY": "HMS_Hodo_S1XY",
        "KLT_HMS_Hodo_S2XY": "HMS_Hodo_S2XY",
        "KLT_HMS_Hodoscope_S1X_Rate": "HMS_Hodoscope_S1X_Rate",
        "KLT_HMS_Hodoscope_S1X_Triggers": "HMS_Hodoscope_S1X_Triggers",
        "KLT_HMS_P_Central": "HMS_P_Central",
        "KLT_HMS_Particle_Mass": "HMS_Particle_Mass",
        "KLT_HMS_Run_Length": "HMS_Run_Length",
        "KLT_Non_Scaler_EDTM_Live_Time": "Non_Scaler_EDTM_Live_Time",
        "KLT_Non_Scaler_EDTM_Live_Time_Corr" : "Non_Scaler_EDTM_Live_Time_Corr",
        "KLT_Non_Scaler_EDTM_Live_Time_Syst_Uncer" : "Non_Scaler_EDTM_Live_Time_Syst_Uncer",
        "KLT_Pre-Scaled_COIN_Triggers": "Pre-Scaled_COIN_Triggers",
        "KLT_Pre-Scaled_HMS_EL-REAL_Triggers": "Pre-Scaled_HMS_EL-REAL_Triggers",
        "KLT_Pre-Scaled_SHMS_3/4_Triggers": "Pre-Scaled_SHMS_3/4_Triggers",
        "KLT_Ps1_factor": "Ps1_factor",
        "KLT_Ps2_factor": "Ps2_factor",
        "KLT_Ps3_factor": "Ps3_factor",
        "KLT_Ps4_factor": "Ps4_factor",
        "KLT_Ps5_factor": "Ps5_factor",
        "KLT_Ps6_factor": "Ps6_factor",
        "KLT_SHMS_3/4_Trigger_Rate": "SHMS_3/4_Trigger_Rate",
        "KLT_SHMS_Aero_ALL_Pion_Eff": "SHMS_Aero_ALL_Pion_Eff",
        "KLT_SHMS_Aero_COIN_Pion_Eff": "SHMS_Aero_COIN_Pion_Eff",
        "KLT_SHMS_Aero_SING_Pion_Eff": "SHMS_Aero_SING_Pion_Eff",
        "KLT_SHMS_Angle": "SHMS_Angle",
        "KLT_SHMS_CPULT": "SHMS_CPULT",
        "KLT_SHMS_Hadron_ALL_TRACK_EFF": "SHMS_Hadron_ALL_TRACK_EFF",
        "KLT_SHMS_Hodo_3_of_4_EFF": "SHMS_Hodo_3_of_4_EFF",
        "KLT_SHMS_Hodo_4_of_4_EFF": "SHMS_Hodo_4_of_4_EFF",
        "KLT_SHMS_Hodo_Plane_1": "SHMS_Hodo_Plane_1",
        "KLT_SHMS_Hodo_Plane_2": "SHMS_Hodo_Plane_2",
        "KLT_SHMS_Hodo_Plane_3": "SHMS_Hodo_Plane_3",
        "KLT_SHMS_Hodo_Plane_4": "SHMS_Hodo_Plane_4",
        "KLT_SHMS_Hodo_S1XY": "SHMS_Hodo_S1XY",
        "KLT_SHMS_Hodo_S2XY": "SHMS_Hodo_S2XY",
        "KLT_SHMS_Hodoscope_S1X_Rate": "SHMS_Hodoscope_S1X_Rate",
        "KLT_SHMS_Hodoscope_S1X_Triggers": "SHMS_Hodoscope_S1X_Triggers",
        "KLT_SHMS_P_Central": "SHMS_P_Central",
        "KLT_SHMS_Particle_Mass": "SHMS_Particle_Mass",
        "KLT_SHMS_Pion_ALL_TRACK_EFF": "SHMS_Pion_ALL_TRACK_EFF",
        "KLT_SHMS_Pion_COIN_TRACK_EFF": "SHMS_Pion_COIN_TRACK_EFF",
        "KLT_SHMS_Pion_SING_TRACK_EFF": "SHMS_Pion_SING_TRACK_EFF",
        "KLT_SHMS_Prot_ALL_TRACK_EFF": "SHMS_Prot_ALL_TRACK_EFF",
        "KLT_SHMS_Prot_COIN_TRACK_EFF": "SHMS_Prot_COIN_TRACK_EFF",
        "KLT_SHMS_Prot_SING_TRACK_EFF": "SHMS_Prot_SING_TRACK_EFF",
        "KLT_SHMS_Run_Length": "SHMS_Run_Length",
        "KLT_Target_Mass_(amu)": "Target_Mass_(amu)",
        "KLT_Total_COIN_Triggers": "Total_COIN_Triggers",
        "KLT_Total_HMS_EL-REAL_Triggers": "Total_HMS_EL-REAL_Triggers",
        "KLT_Total_SHMS_3/4_Triggers": "Total_SHMS_3/4_Triggers",
        "coinblock_corr": "coinblock_corr",
        "coinblock_sys_unct": "coinblock_sys_unct",
        "coinblock_stat_unct": "coinblock_stat_unct",
        "KLT_Target_BoilingCorr" : "Target_BoilingCorr",
        "KLT_Target_BoilingCorr_SysUncer" : "Target_BoilingCorr_SysUncer",
    }

    lines = open(path, "r").readlines()

    # find all line starts with the prefixes defined in required_keys
    lines = [
        line.strip()
        for line in lines
        if ":" in line and line.split(":", 1)[0].strip() in required_keys
    ]

    found_keys = [l.split(":")[0].strip() for l in lines]
    for key in required_keys.keys():
        if key not in found_keys:
            raise KeyError(f"Required key '{key}' not found in the file.")

    out = {}
    for l in lines:
        if "+-" in l:
            key, value = l.split(":")
            key = key.strip()
            value, err = value.split("+-")
            outkey = required_keys[key.strip()]
            value = value.strip().split(" ")[0].strip()
            err = err.strip().split(" ")[0].strip()

            out[outkey] = float(value.strip())
            out[f"{outkey}_ERROR"] = float(err.strip())
        else:
            key, value = l.split(":")
            outkey = required_keys[key.strip()]
            value = value.strip().split(" ")[0].strip()
            out[outkey] = float(value.strip())
    return out


def load_json(file_path):
    with open(file_path, "r") as f:
        return json.load(f)


def write_json(content: dict, fname: str):
    fname = pathlib.Path(fname)
    with fname.open("wt") as handle:
        json.dump(content, handle, indent=4, sort_keys=False)


def dict_to_csv(data: dict, out_path: str):
    if not data:
        raise ValueError("Input dictionary is empty")

    fieldnames = list(next(iter(data.values())).keys())

    with open(out_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data.values())


def load_run_list(file_path, keys: list[str]):
    d = load_json(file_path)
    for key in keys:
        if key not in d:
            raise KeyError(f"Key '{key}' not found in run_info.")
    return {k: v for k, v in d.items() if k in keys}


if __name__ == "__main__":
    main()
