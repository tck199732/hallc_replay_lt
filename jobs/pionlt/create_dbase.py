#!/usr/bin/env python3
import json
import re
from pathlib import Path

JOB_DIR = Path(__file__).resolve().parent
REPLAY_DIR = JOB_DIR.parents[1]
COIN_DBASE = Path("DBASE/COIN")
PIONLT_DBASE = COIN_DBASE / "DB_PionLT"
SOURCE_DBASE = PIONLT_DBASE / "standard_PionLT.database"
SOURCE_KINEMATICS = PIONLT_DBASE / "standard_PionLT.kinematics"
OUTPUT_DBASE = COIN_DBASE / "standard_PionLT_NoOffsets.database"
OUTPUT_KINEMATICS = PIONLT_DBASE / "standard_PionLT_NoOffsets.kinematics"
PARAM_DIR = PIONLT_DBASE / "PionLT_Calib_NoOffsets"


def load_kinematics(runs):
    """Collect the original kinematic assignments for each requested run."""
    kinematics = {}
    matching_runs = []
    for line in (REPLAY_DIR / SOURCE_KINEMATICS).read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue

        header = re.fullmatch(r"(\d+)(?:\s*-\s*(\d+))?", line)
        if header:
            low = int(header[1])
            high = int(header[2] or header[1])
            matching_runs = [run for run in runs if low <= run <= high]
        elif "=" in line:
            key = line.split("=", 1)[0].strip()
            for run in matching_runs:
                kinematics.setdefault(run, {})[key] = line

    missing_runs = sorted(set(runs) - kinematics.keys())
    if missing_runs:
        raise ValueError(f"Runs missing from {SOURCE_KINEMATICS}: {missing_runs}")

    return kinematics


def main():
    runs = sorted({
        int(run)
        for arm in ("hms", "shms")
        for group in json.loads((JOB_DIR / f"sieve/{arm}.json").read_text()).values()
        for run in group["data_runs"] + group.get("dummy_runs", [])
    })

    lines = [
        line.strip()
        for line in (REPLAY_DIR / SOURCE_DBASE).read_text().splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    calibrations = {}
    for index in range(0, len(lines), 3):
        header, param_line, kine_line = lines[index:index + 3]
        low, _, high = header.partition("-")
        for run in runs:
            if int(low) <= run <= int(high or low):
                source_kine = Path(kine_line.split("=", 1)[1].strip().strip('"'))
                if source_kine != SOURCE_KINEMATICS:
                    raise ValueError(
                        f"Unexpected kinematics file for run {run}: {source_kine}"
                    )
                calibrations[run] = param_line.split("=", 1)[1].strip().strip('"')

    missing_runs = sorted(set(runs) - calibrations.keys())
    if missing_runs:
        raise ValueError(f"Runs missing from {SOURCE_DBASE}: {missing_runs}")

    kinematics = load_kinematics(runs)
    kine_entries = []
    entries = []
    output_params = {}
    for run in runs:
        source_param = calibrations[run]
        params = (REPLAY_DIR / source_param).read_text()
        for arm, name in (("HMS", "hmsflags"), ("SHMS", "shmsflags")):
            prefix = f"PARAM/{arm}/GEN/PionLT_PARAM/{name}_HeePCoin"
            no_offset = f"{prefix}_No_Offset.param"
            if not (REPLAY_DIR / no_offset).is_file():
                raise FileNotFoundError(REPLAY_DIR / no_offset)
            params = re.sub(
                rf"{prefix}_Global_Offset[^\s\"]*\.param",
                no_offset,
                params,
            )
            if not re.search(
                rf'^\s*#include\s+"{re.escape(no_offset)}"', params, re.MULTILINE
            ):
                raise ValueError(f"Missing {arm} no-offset flag include for run {run}")

        output_param = PARAM_DIR / f"{run:05d}.param"
        output_params[output_param] = params
        kine_entries.append("\n".join([str(run), *kinematics[run].values()]))
        entries.append(
            f'{run}-{run}\n'
            f'g_ctp_parm_filename = "{output_param}"\n'
            f'g_ctp_kinematics_filename = "{OUTPUT_KINEMATICS}"'
        )

    (REPLAY_DIR / PARAM_DIR).mkdir(parents=True, exist_ok=True)
    for output_param, params in output_params.items():
        (REPLAY_DIR / output_param).write_text(params)
    (REPLAY_DIR / OUTPUT_KINEMATICS).write_text("\n\n".join(kine_entries) + "\n")
    (REPLAY_DIR / OUTPUT_DBASE).write_text("\n\n".join(entries) + "\n")
    print(f"Wrote {OUTPUT_KINEMATICS} for {len(runs)} sieve runs.")
    print(f"Wrote {OUTPUT_DBASE} for {len(runs)} sieve runs.")

    (REPLAY_DIR / PARAM_DIR / ".gitignore").write_text("*\n")


if __name__ == "__main__":
    main()
