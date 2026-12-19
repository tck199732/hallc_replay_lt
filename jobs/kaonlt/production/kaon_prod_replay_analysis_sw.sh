#! /bin/bash

# Input params - run number and max number of events
RUNNUMBER=$1
TARGET=$2
MAXEVENTS=-1
DATA_DIR="./cache"
# MAXEVENTS=20000


# Volatile Path: /volatile/hallc/c-kaonlt/ckin
# Analysis Path: /group/c-kaonlt/USERS/ckin
# HCANA Path: /group/c-kaonlt/hcana
# Replay Path: /group/c-kaonlt/USERS/ckin/hallc_replay_lt
# Util Path: /group/c-kaonlt/USERS/ckin/hallc_replay_lt/UTIL_KAONLT
# Package Path: /home/ckin/.local/lib/python3.4/site-packages/ltsep
# Output Path: /group/c-kaonlt/USERS/ckin/hallc_replay_lt/UTIL_KAONLT/OUTPUT/Analysis
# Root Path: /group/c-kaonlt/USERS/ckin/hallc_replay_lt/UTIL_KAONLT/ROOTfiles/Analysis
# Report Path: /group/c-kaonlt/USERS/ckin/hallc_replay_lt/UTIL_KAONLT/REPORT_OUTPUT/Analysis
# Cut Path: /group/c-kaonlt/USERS/ckin/hallc_replay_lt/UTIL_KAONLT/DB/CUTS
# Param Path: /group/c-kaonlt/USERS/ckin/hallc_replay_lt/UTIL_KAONLT/DB/PARAM
# Script Path: /group/c-kaonlt/USERS/ckin/hallc_replay_lt/UTIL_KAONLT/scripts
# Analysis Type: Kaon
# User: ckin
# Host: ifarm2401.jlab.org

VOLATILEPATH="/volatile/hallc/c-kaonlt/${USER}"
ANALYSISPATH="/group/c-kaonlt/USERS/${USER}"
# HCANAPATH="/group/c-kaonlt/hcana" # wrong
# HCANAPATH="/group/c-kaonlt/hcana_09_07_24_Root6_24_08_Alma9"
HCANAPATH="/group/c-kaonlt/hcana_14_05_26"

REPLAYPATH="${ANALYSISPATH}/hallc_replay_lt"
UTILPATH="${REPLAYPATH}/UTIL_KAONLT"
OUTPATH="${UTILPATH}/OUTPUT/Analysis"
ROOTPATH="${UTILPATH}/ROOTfiles/Analysis"
REPORTPATH="${UTILPATH}/REPORT_OUTPUT/Analysis"
CUTPATH="${UTILPATH}/DB/CUTS"
PARAMPATH="${UTILPATH}/DB/PARAM"
SCRIPTPATH="${UTILPATH}/scripts"
ANATYPE="Kaon"
USER="${USER}"
HOST="${HOSTNAME}"

HCANA_EXE="${HCANAPATH}/build/bin/hcana"

# #################################################################################################################################################

cd "$HCANAPATH"
source "$HCANAPATH/setup.sh"

cd "$REPLAYPATH"
source "$REPLAYPATH/setup.sh"

# ###################################################################################################################################################
###################################################################################################################################################
# if [ ! -f "$UTILPATH/ROOTfiles/Scalers/coin_replay_scalers_${RUNNUMBER}_${MAXEVENTS}.root" ]; then
#     eval "$HCANA_EXE -l -q -b \"SCRIPTS/COIN/SCALERS/replay_coin_scalers_updated.C($RUNNUMBER,${MAXEVENTS})\""
#     cd "$REPLAYPATH/CALIBRATION/bcm_current_map"
#     root -b -l<<EOF 
# .L ScalerCalib.C
# .x run.C("${UTILPATH}/ROOTfiles/Scalers/coin_replay_scalers_${RUNNUMBER}_${MAXEVENTS}.root")
# .q  
# EOF
#     mv bcmcurrent_${RUNNUMBER}_.param $REPLAYPATH/PARAM/HMS/BCM/CALIB/bcmcurrent_$RUNNUMBER.param
#     cd $REPLAYPATH
# else echo "Scaler replayfile already found for this run in $REPLAYPATH/ROOTfiles/Scalers - Skipping scaler replay step"
# fi

"$HCANA_EXE" -l -q -b \
    "SCRIPTS/COIN/PRODUCTION/FullReplay_KaonLT_Phys_Prod.C($RUNNUMBER,$MAXEVENTS,false,\"$DATA_DIR\")"
