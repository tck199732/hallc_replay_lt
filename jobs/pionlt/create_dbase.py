#!/usr/bin/env python3
import json
from pathlib import Path

JOB_DIR = Path(__file__).resolve().parent
REPLAY_DIR = JOB_DIR.parents[1]
COIN_DBASE = Path("DBASE/COIN")
SOURCE_DBASE = COIN_DBASE / "DB_PionLT/standard_PionLT.database"
OUTPUT_DBASE = COIN_DBASE / "standard_PionLT_NoOffsets.database"
PARAM_DIR = COIN_DBASE / "DB_PionLT/PionLT_Calib_NoOffsets"


def main():
    run_list = json.loads((JOB_DIR / "sieve/run_list.json").read_text())
    runs = sorted({int(run) for group in run_list.values() for run in group["data_runs"]})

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
                calibrations[run] = (
                    param_line.split("=", 1)[1].strip().strip('"'),
                    kine_line,
                )

    missing_runs = sorted(set(runs) - calibrations.keys())
    if missing_runs:
        raise ValueError(f"Runs missing from {SOURCE_DBASE}: {missing_runs}")

    (REPLAY_DIR / PARAM_DIR).mkdir(parents=True, exist_ok=True)
    entries = []
    for run in runs:
        source_param, kine_line = calibrations[run]
        params = (REPLAY_DIR / source_param).read_text()
        for arm, name in (("HMS", "hmsflags"), ("SHMS", "shmsflags")):
            prefix = f"PARAM/{arm}/GEN/PionLT_PARAM/{name}_HeePCoin"
            params = params.replace(f"{prefix}_Global_Offset.param", f"{prefix}_No_Offset.param")

        output_param = PARAM_DIR / f"{run:05d}.param"
        (REPLAY_DIR / output_param).write_text(params)
        entries.append(f'{run}-{run}\ng_ctp_parm_filename = "{output_param}"\n{kine_line}')

    (REPLAY_DIR / OUTPUT_DBASE).write_text("\n\n".join(entries) + "\n")
    print(f"Wrote {OUTPUT_DBASE} for {len(runs)} sieve runs.")

    (REPLAY_DIR / PARAM_DIR / ".gitignore").write_text("*\n")


if __name__ == "__main__":
    main()
