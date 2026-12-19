# KaonLT replay jobs

Each workflow folder contains its Bash runner, submitter, run list, and Slurm settings. The examples use paths from the repository root. You can also run the Bash runner and `submit.py` directly from within a workflow folder.

Use `jobs/kaonlt/create_dbase.py` to prepare the zero-offset replay database and `jobs/kaonlt/check_missing_runs_cache.py` to find raw files that need staging.

## Replay one run

```sh
bash jobs/kaonlt/production/kaon_prod_replay_analysis_sw.sh 8192 LH2
bash jobs/kaonlt/heep/coin_heepYield.sh 4827
bash jobs/kaonlt/sieve/run_optics.sh 6620
```

HeeP accepts an optional second positional argument for the maximum number of events and defaults to all events. The runners use their configured JLab replay paths.

## Submit a batch

```sh
python3 jobs/kaonlt/production/submit.py
python3 jobs/kaonlt/heep/submit.py
python3 jobs/kaonlt/sieve/submit.py
```

Each command submits every run in its folder's `run_list.json`. Production uses `LH2` for data runs and `Dummy10cm` for dummy runs. Add `--debug` to write the Slurm scripts to `ROOTfiles/` for review before submitting.
