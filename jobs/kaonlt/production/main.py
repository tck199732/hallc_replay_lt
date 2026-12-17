#!/usr/bin/env python3
import argparse
import pathlib
import subprocess

REPLAYPATH = pathlib.Path(__file__).resolve().parents[3]
UTILPATH = REPLAYPATH / "UTIL_KAONLT"

SCRIPT = UTILPATH / "scripts/online_physics/KaonLT/kaon_prod_replay_analysis_sw.sh"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run a KaonLT production replay.")
    parser.add_argument("--run-number", type=int, default=5013)
    parser.add_argument(
        "--target",
        choices=[
            "LH2",
            "LD2",
            "Dummy10cm",
            "Carbon0p5",
            "AuFoil",
            "Optics1",
            "Optics2",
            "CarbonHole",
        ],
        default="LH2",
    )
    args = parser.parse_args()
    assert (
        str(args.run_number).isdigit() and len(str(args.run_number)) == 4
    ), "Run number must be a positive integer of length 4."

    if not SCRIPT.exists():
        raise FileNotFoundError(f"Replay script not found at path: {SCRIPT}")

    print(f"Running {SCRIPT.name} for run {args.run_number}", flush=True)
    subprocess.run(
        [str(SCRIPT), str(args.run_number), args.target],
        cwd=REPLAYPATH,
        check=True,
    )
