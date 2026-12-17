#!/usr/bin/env python3
import argparse
import pathlib
import subprocess

REPLAYPATH = pathlib.Path(__file__).resolve().parents[3]
UTILPATH = REPLAYPATH / "UTIL_KAONLT"

SCRIPT = UTILPATH / "scripts/heep/coin_heepYield.sh"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run a KaonLT HeeP coincidence replay.")
    parser.add_argument("--run-number", type=int, default=5013)
    parser.add_argument("--max-events", type=int, nargs=1, default=[])
    args = parser.parse_args()
    assert (
        str(args.run_number).isdigit() and len(str(args.run_number)) == 4
    ), "Run number must be a positive integer of length 4."

    if not SCRIPT.exists():
        raise FileNotFoundError(f"Replay script not found at path: {SCRIPT}")

    print(f"Running {SCRIPT.name} for run {args.run_number}", flush=True)
    subprocess.run(
        [str(SCRIPT), str(args.run_number), *map(str, args.max_events)],
        cwd=REPLAYPATH,
        check=True,
    )
