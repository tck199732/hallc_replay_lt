#!/bin/bash
set -e

# Input param - run number
RUNNUMBER=$1
MAXEVENTS=-1
if [[ -z "$RUNNUMBER" ]]; then
    echo "Usage: $0 RUNNUMBER" >&2
    exit 1
fi

VOLATILEPATH="/volatile/hallc/c-kaonlt/${USER}"
ANALYSISPATH="/group/c-kaonlt/USERS/${USER}"
HCANAPATH="/group/c-kaonlt/hcana_14_05_26"

REPLAYPATH="${REPLAYPATH:-${ANALYSISPATH}/hallc_replay_lt}"
UTILPATH="${REPLAYPATH}/UTIL_PION"
OUTPATH="${UTILPATH}/OUTPUT/Analysis"
ROOTPATH="${UTILPATH}/ROOTfiles/Analysis"
REPORTPATH="${UTILPATH}/REPORT_OUTPUT/Analysis"
CUTPATH="${UTILPATH}/DB/CUTS"
PARAMPATH="${UTILPATH}/DB/PARAM"
SCRIPTPATH="${UTILPATH}/scripts"
ANATYPE="Pion"
HOST="${HOSTNAME}"

HCANA_EXE="${HCANAPATH}/build/bin/hcana"
OUTPUT_DIR="ROOTfiles/Analysis/50k"
DBASE="DBASE/COIN/standard_PionLT_NoOffsets.database"
DATA_DIR="./cache_pionlt"

cd "$HCANAPATH"
source "$HCANAPATH/setup.sh"

cd "$REPLAYPATH"
source "$REPLAYPATH/setup.sh"

"$HCANA_EXE" -l -q -b "SCRIPTS/HMS/PRODUCTION/replay_production_hms_coin.C($RUNNUMBER,$MAXEVENTS,0,\"$OUTPUT_DIR\",\"$DBASE\",\"$DATA_DIR\")"

"$HCANA_EXE" -l -q -b "SCRIPTS/SHMS/PRODUCTION/replay_production_shms_coin.C($RUNNUMBER,$MAXEVENTS,0,\"$OUTPUT_DIR\",\"$DBASE\",\"$DATA_DIR\")"
