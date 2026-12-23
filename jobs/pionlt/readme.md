# PionLT sieve jobs

The HMS and SHMS replay lists are in `sieve/hms.json` and `sieve/shms.json`.
Generate the shared zero-offset database and preview the Slurm scripts under
`ROOTfiles/`:

```sh
python3 jobs/pionlt/create_dbase.py
python3 jobs/pionlt/sieve/submit.py --arm hms --debug
python3 jobs/pionlt/sieve/submit.py --arm shms --debug
```

On the JLab farm, check which raw files need staging:

```sh
python3 jobs/pionlt/check_missing_runs_cache.py
```

Replay a run independently for each arm:

```sh
REPLAYPATH="$PWD" bash jobs/pionlt/sieve/run_optics_hms.sh 13045
REPLAYPATH="$PWD" bash jobs/pionlt/sieve/run_optics_shms.sh 13045
```

Omit `--debug` to submit jobs. The default `--arm both` submits both lists.
