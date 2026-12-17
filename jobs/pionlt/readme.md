# PionLT sieve jobs

From the replay repository root, generate the zero-offset database and preview the batch:

```sh
python3 jobs/pionlt/create_dbase.py
python3 jobs/pionlt/sieve/submit.py --debug
```

The generator writes calibration files for the 15 sieve runs, using the standard PionLT kinematics and the zero-offset HMS and SHMS flags. The batch preview writes Slurm scripts under `ROOTfiles/`.

Run one replay or submit the batch:

```sh
python3 jobs/pionlt/sieve/main.py --run-number 11845
python3 jobs/pionlt/sieve/submit.py
```

The runner uses `UTIL_PION/scripts/optics/run_optics.sh` and expects `hcana` at the replay repository root. Use `python3 jobs/pionlt/check_missing_runs_cache.py` to list raw files that need staging on the farm.
