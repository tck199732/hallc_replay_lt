#!/usr/bin/env python
import pathlib
import itertools
import json
from typing import Optional

JOB_DIR = pathlib.Path(__file__).resolve().parent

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


def main():

    prod_settings = [
        f"Q{q2}_W{w}_{shms}_{eps}"
        for (q2, w), (shms, eps) in itertools.product(Q2_W, SHMS_EPS)
    ]

    run_list_prod = load_json(JOB_DIR / "production/run_list.json")
    run_list_heep = load_json(JOB_DIR / "heep/run_list.json")
    run_list_sieve = {
        f"{arm}_{key}": group
        for arm in ("hms", "shms")
        for key, group in load_json(JOB_DIR / f"sieve/{arm}.json").items()
    }

    required_prod_files = check_required_files(run_list_prod, prod_settings)
    required_heep_files = check_required_files(run_list_heep, HEEP_SETTINGS)
    required_sieve_files = check_required_files(run_list_sieve, None)

    print("\n")
    print(f"Required production cache files :")
    print("-" * 80)

    chain_prod = " ".join(required_prod_files)
    print(chain_prod)

    print("\n")
    print("-" * 80)
    print("\n")

    print(f"Required HEEP cache files :")
    print("-" * 80)

    chain_heep = " ".join(required_heep_files)
    print(chain_heep)
    print("\n")
    print("-" * 80)

    print(f"Required Sieve cache files :")
    print("-" * 80)

    chain_sieve = " ".join(required_sieve_files)
    print(chain_sieve)
    print("\n")
    print("-" * 80)

def check_required_files(run_info: dict[str, dict], keys:Optional[list[str]]) -> list[str]:
    """
    Extract missing cache files for the given run information and keys.

    Parameters
    ----------
    run_info : dict[str, dict]
        Dictionary containing {
            key: {
                "data_runs": list[int|str],
                "dummy_runs": list[int|str],
                "additional_info" : ...
            }
        }
    keys : list[str]
        List of keys to check in the run information.

    Returns
    -------
    list[str]
        List of required cache files that are missing from the cache directory.

    """
    if keys is None:
        keys = list(run_info.keys())

    for key in keys:
        if key not in run_info:
            raise KeyError(f"Missing run list for key: {key}")

    required_runs = []
    for key in keys:
        runs = run_info[key]["data_runs"] 
        dummy_runs = run_info[key].get("dummy_runs", [])
        runs += dummy_runs
        required_runs.extend(runs)

        print(f"Processing key: {key} with {len(runs)} runs.")

    try:
        required_runs = list(map(int, required_runs))
    except ValueError as e:
        raise ValueError(f"Error converting runs to integers: {e}")

    cache_dir = pathlib.Path("/cache/hallc/spring17/raw")
    tape_dir = pathlib.Path("/mss/hallc/spring17/raw")
    required_cache_file = [
        tape_dir / f"coin_all_{run:05d}.dat"
        for run in set(required_runs)
        if not (cache_dir / f"coin_all_{run:05d}.dat").exists()
    ]

    for f in required_cache_file:
        if not f.exists():
            print(f"Required cache file missing: {f}.")

    return [str(f) for f in required_cache_file]


def load_json(file_path):
    with open(file_path, "r") as f:
        return json.load(f)


if __name__ == "__main__":
    main()
