# PionLT sieve jobs

From the replay repository root, generate the zero-offset database and preview the batch:

```sh
python3 jobs/pionlt/create_dbase.py
python3 jobs/pionlt/sieve/submit.py --debug
```

The generator writes calibration files for the sieve runs in `run_list.json`, using the standard PionLT kinematics and the zero-offset HMS and SHMS flags. The batch preview writes Slurm scripts under `ROOTfiles/`.

Run one replay or submit the batch:

```sh
REPLAYPATH="$PWD" bash jobs/pionlt/sieve/run_optics.sh 11845
python3 jobs/pionlt/sieve/submit.py
```

The Bash runner loads the HCANA setup and runs both arms. It uses `/group/c-kaonlt/hcana_14_05_26` and accepts `REPLAYPATH` to select the replay checkout. Use `python3 jobs/pionlt/check_missing_runs_cache.py` to list raw files that need staging on the farm.
