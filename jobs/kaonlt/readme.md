# KaonLT replay jobs

Each workflow folder contains its runner, submitter, run list, and Slurm settings. The examples use paths from the repository root. You can also run `main.py` and `submit.py` directly from within a workflow folder.

Use `jobs/kaonlt/create_dbase.py` to prepare the zero-offset replay database and `jobs/kaonlt/check_missing_runs_cache.py` to find raw files that need staging.

## Replay one run

```sh
python3 jobs/kaonlt/production/main.py --run-number 8192 --target LH2
python3 jobs/kaonlt/heep/main.py --run-number 4827
python3 jobs/kaonlt/sieve/main.py --run-number 6620
```

HeeP accepts `--max-events` and defaults to all events. The sieve runner uses `UTIL_KAONLT/scripts/online_physics/KaonLT/optics/run_optics.sh` at JLab.

## Submit a batch

```sh
python3 jobs/kaonlt/production/submit.py
python3 jobs/kaonlt/heep/submit.py
python3 jobs/kaonlt/sieve/submit.py
```

Each command submits every run in its folder's `run_list.json`. Production uses `LH2` for data runs and `Dummy10cm` for dummy runs. Add `--debug` to write the Slurm scripts to `ROOTfiles/` for review before submitting.
