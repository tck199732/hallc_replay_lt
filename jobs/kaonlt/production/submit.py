#!/usr/bin/env python3
import argparse
import json
import os
import pathlib
import shlex
import time
from datetime import datetime

from sbatch import count_user_jobs, submit_sbatch_script

N_JOBS_STOP_WAITING = 1000
JOB_DIR = pathlib.Path(__file__).resolve().parent
REPLAYPATH = JOB_DIR.parents[2]
SBATCH_JSON = JOB_DIR / "sbatch.json"
SBATCH_SCRIPTS_DIR = REPLAYPATH / "ROOTfiles"


def submit(
    run_dict: dict[str, dict],
    *,
    data_target=None,
    dummy_target=None,
    debug: bool = False,
):
    n_jobs = sum(
        len(runs["data_runs"]) + len(runs.get("dummy_runs", []))
        for runs in run_dict.values()
    )

    job_count = 0
    for setting, run_list in run_dict.items():
        data_runs = run_list["data_runs"]
        dummy_runs = run_list.get("dummy_runs", [])
        targets = [data_target] * len(data_runs) + [dummy_target] * len(dummy_runs)

        for run, target in zip(data_runs + dummy_runs, targets):
            while not debug and count_user_jobs() > N_JOBS_STOP_WAITING:
                print(
                    f"Submitted job {job_count}/{n_jobs}, now waiting no. of jobs running <= {N_JOBS_STOP_WAITING}...",
                    end="\r",
                    flush=True,
                )
                time.sleep(20)

            submit_a_job(run, setting, target=target, debug=debug)
            job_count += 1

    action = "Prepared" if debug else "Processed"
    print(f"{action} {job_count}/{n_jobs} jobs")


def submit_a_job(run, tag: str, target=None, debug: bool = False):
    """Submit a replay job to Slurm."""
    run_number = int(str(run))
    if not 1000 <= run_number <= 9999:
        raise ValueError("Run number must be a four-digit positive integer.")
    if target is None:
        target = "LH2"
    if target not in (
        "LH2",
        "LD2",
        "Dummy10cm",
        "Carbon0p5",
        "AuFoil",
        "Optics1",
        "Optics2",
        "CarbonHole",
    ):
        raise ValueError(f"Invalid target: {target}")

    sbatch_config = load_json(SBATCH_JSON)
    sbatch_config["job-name"] = f"replay_{run}_{tag}"

    farm_out = (
        pathlib.Path("/farm_out") / os.environ["USER"] / "replay" / datetime.now().strftime("%Y-%m-%d")
    )
    sbatch_config["output"] = str(farm_out / f"slurm_logs/{run}.out")
    sbatch_config["error"] = str(farm_out / f"slurm_logs/{run}.err")

    command = "\n".join(
        [
            "module use /cvmfs/oasis.opensciencegrid.org/jlab/scicomp/sw/el9/modulefiles",
            "module load root/6.24.08-gcc11.4.0",
            shlex.join(
                ["bash", str(JOB_DIR / "kaon_prod_replay_analysis_sw.sh"), str(run_number), target]
            ),
        ]
    )
    submit_sbatch_script(
        command=command,
        sbatch_settings=sbatch_config,
        sbatch_path=SBATCH_SCRIPTS_DIR / f"{run}.sb",
        root_dir=REPLAYPATH,
        debug=debug,
    )


def load_json(file_path):
    with open(file_path, "r") as f:
        return json.load(f)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Submit KaonLT production replays.")
    parser.add_argument("-d", "--debug", action="store_true", help="Write Slurm scripts only.")
    args = parser.parse_args()
    submit(
        load_json(JOB_DIR / "run_list.json"),
        data_target="LH2",
        dummy_target="Dummy10cm",
        debug=args.debug,
    )
