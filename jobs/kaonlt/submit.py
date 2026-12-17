#!/usr/bin/env python
import json
import argparse
import os
import pathlib
import itertools
import time
from datetime import datetime
from typing import Optional

from sbatch import (
    count_user_jobs,
    format_program_settings,
    submit_sbatch_script,
)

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

N_JOBS_STOP_WAITING = 1000

SBATCH_JSON = "sbatch.json"
SCRIPT = "main.py"


PWD = pathlib.Path.cwd()
SBATCH_SCRIPTS_DIR = PWD.parent.parent / "ROOTfiles"

###############################################################################################################################################


def main(args):

    if args.run_type in ("prod", "all"):
        prod_settings = [
            f"Q{q2}_W{w}_{shms}_{eps}"
            for (q2, w), (shms, eps)
            in itertools.product(Q2_W, SHMS_EPS)
        ]

        prod_run_dict = load_run_list(
            "run_list/production.json", prod_settings
        )

        # uncomment for debugging
        # prod_run_dict = {
        #     "Q2p1_W2p95_left_low": {
        #         "data_runs": [
        #             "7904",
        #         ],
        #         "dummy_runs": []
        #     }
        # }

        print(prod_run_dict)

        # submit(prod_run_dict, runtype="Prod", debug=args.debug)

    if args.run_type in ("heep", "all"):
        heep_run_dict = load_run_list(
            "run_list/heep.json", HEEP_SETTINGS
        )
        # heep_run_dict = {
        #     "6p2": {
        #         "arm": "coin",
        #         "date": "Spring19",
        #         "data_runs": [
        #             7866,
        #             7867
        #         ],
        #         "dummy_runs": [
        #             7868
        #         ]
        #     },
        # }        

        # submit(heep_run_dict, runtype="HeePCoin", debug=args.debug)

    if args.run_type in ("sieve", "all"):
        sieve_run_dict = load_run_list(
            "run_list/sieve.json", None
        )
        sieve_run_dict = {
            list(sieve_run_dict.keys())[0] : {"data_runs": sieve_run_dict[list(sieve_run_dict.keys())[0]]["data_runs"][:1]}
        }
        print(sieve_run_dict)
        # submit(sieve_run_dict, runtype="Sieve", debug=args.debug)    


def submit(run_dict: dict[str, dict], runtype: str = "Prod", debug: bool = False):

    n_jobs = sum(len(v["data_runs"]) + len(v["dummy_runs"]) for v in run_dict.values())

    job_count = 0
    for prod_setting, run_list in run_dict.items():
        data_runs = run_list["data_runs"]
        dummy_runs = run_list["dummy_runs"]
        target = ["LH2"] * len(data_runs) + ["Dummy10cm"] * len(dummy_runs)

        for run, tgt in zip(data_runs + dummy_runs, target):
            print(f"Submitting job for run {run} with target {tgt}...")

            while count_user_jobs() > N_JOBS_STOP_WAITING:
                print(
                    f"Submitted job {job_count}/{n_jobs}, now waiting no. of jobs running <= {N_JOBS_STOP_WAITING}...",
                    end="\r",
                    flush=True,
                )
                time.sleep(20)

            job_count += 1

            submit_a_job(run, prod_setting, runtype=runtype, target=tgt, debug=debug)
            print(f"Submitted job {job_count}/{n_jobs}", end="\r", flush=True)

    print(f"\nAll jobs submitted: {job_count}/{n_jobs}")


def submit_a_job(
    run: int,
    tag: str,
    runtype: str = "Prod",
    target: str = "LH2",
    debug: bool = False,
):
    """
    Submit a job to the SLURM scheduler with the specified run number and target.
    """

    sbatch_config = load_json(SBATCH_JSON)

    # modify job-name and slurm_log format
    sbatch_config["job-name"] = f"replay_{run}_{tag}"
    sbatch_config["ntasks"] = 1
    sbatch_config["cpus-per-task"] = 1

    farm_out = pathlib.Path("/farm_out") / os.environ["USER"] / "replay" / datetime.now().strftime("%Y-%m-%d")
    sbatch_config["output"] = str(farm_out / f"slurm_logs/{run}.out")
    sbatch_config["error"] = str(farm_out / f"slurm_logs/{run}.err")

    sbatch_pth = SBATCH_SCRIPTS_DIR / f"{run}.sb"
    sbatch_pth.parent.mkdir(parents=True, exist_ok=True)

    program_settings = format_program_settings(
        {
            "--run-type": runtype,
            "--target": target,
            "--run-number": run,
        }
    )

    cmd = "\n".join(
        [
            "module use /cvmfs/oasis.opensciencegrid.org/jlab/scicomp/sw/el9/modulefiles",
            "module load root/6.24.08-gcc11.4.0",
            f"python {SCRIPT} {program_settings}",
        ]
    )

    submit_sbatch_script(
        command=cmd,
        sbatch_settings=sbatch_config,
        sbatch_path=sbatch_pth,
        root_dir=pathlib.Path.cwd(),
        debug=debug,
    )


def load_json(file_path):
    with open(file_path, "r") as f:
        return json.load(f)


def load_run_list(file_path, keys: Optional[list[str]]):
    d = load_json(file_path)
    if keys is None:
        return d
    for key in keys:
        if key not in d:
            raise KeyError(f"Key '{key}' not found in run_info.")
    return {k: v for k, v in d.items() if k in keys}

 


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "-d", "--debug",
        action="store_true",
        help="Enable debug mode.",
    )

    parser.add_argument(
        "-t", "--run-type",
        choices=["prod", "heep", "sieve", "all"],
        default="all",
        help="Run type to submit (default: %(default)s).",
    )

    main(parser.parse_args())