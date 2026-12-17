#!/usr/bin/env python3
import argparse
import os
import pathlib
import subprocess

REPLAYPATH = pathlib.Path(__file__).resolve().parents[3]
SCRIPT = REPLAYPATH / "UTIL_PION/scripts/optics/run_optics.sh"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run a PionLT sieve replay.")
    parser.add_argument("--run-number", type=int, required=True)
    args = parser.parse_args()
    if not 10000 <= args.run_number <= 99999:
        parser.error("--run-number must be a five-digit positive integer")

    if not SCRIPT.exists():
        raise FileNotFoundError(f"Replay script not found at path: {SCRIPT}")

    print(f"Running {SCRIPT.name} for run {args.run_number}", flush=True)
    subprocess.run(
        [str(SCRIPT), str(args.run_number)],
        cwd=REPLAYPATH,
        env={**os.environ, "REPLAYPATH": str(REPLAYPATH)},
        check=True,
    )
