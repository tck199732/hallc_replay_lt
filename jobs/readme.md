# workflow

The scripts here is responsible for submitting replay with ZERO offsets. This is the most optimized way since the costly part is track fitting and data loading. Once replayed, kinematics calculation can be executed with not much cost after vectorizing in python. This allows one to optimize heep offset, hms saturation correction without running hcana :D

1. run `create_dbase.py` to generate database files such as a new version of `standard_OfflineKaonLT.kinematics`. 
2. run `check_missing_runs_cache.py` to if required files are in cache. If not, jcache them.
3. use `submit.py` to submit all jobs.