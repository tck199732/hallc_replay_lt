#!/usr/bin/env python
import pathlib
import itertools
import json
from typing import Optional

###############################################################################################################################################

def main():


    run_list_sieve = load_json(pathlib.Path(__file__).resolve().parent / "sieve/run_list.json")
    required_sieve_files = check_required_files(run_list_sieve, None)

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

    cache_dir = pathlib.Path("/cache/hallc/c-pionlt/raw")
    tape_dir = pathlib.Path("/mss/hallc/c-pionlt/raw")

    existing_tape_files = set(tape_dir.glob("*.dat"))
    existing_cache_files = set(cache_dir.glob("*.dat"))

    required_suffixes = tuple(
        f"_{run:05d}.dat" for run in set(required_runs)
    )

    required_tape_file = sorted(
        f for f in existing_tape_files
        if f.name.endswith(required_suffixes)
        and (cache_dir / f.name) not in existing_cache_files
    )    

    for f in required_tape_file:
        if not f.exists():
            print(f"Required cache file missing: {f}.")

    return [str(f) for f in required_tape_file]


def load_json(file_path):
    with open(file_path, "r") as f:
        return json.load(f)


if __name__ == "__main__":
    main()
