#!/usr/bin/env python3
import json
from pathlib import Path

JOB_DIR = Path(__file__).resolve().parent
CACHE_DIR = Path("/cache/hallc/c-pionlt/raw")
TAPE_DIR = Path("/mss/hallc/c-pionlt/raw")


def main():
    if not CACHE_DIR.is_dir() or not TAPE_DIR.is_dir():
        raise SystemExit(f"Cannot access {CACHE_DIR} or {TAPE_DIR}.")

    runs = {
        int(run)
        for arm in ("hms", "shms")
        for group in json.loads((JOB_DIR / f"sieve/{arm}.json").read_text()).values()
        for run in group["data_runs"] + group.get("dummy_runs", [])
    }

    missing = []
    for run in sorted(runs):
        name = f"shms_all_{run:05d}.dat"
        if (TAPE_DIR / name).is_file() and not (CACHE_DIR / name).is_file():
            missing.append(str(TAPE_DIR / name))

    print(" ".join(missing))


if __name__ == "__main__":
    main()
