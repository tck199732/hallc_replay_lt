#!/bin/bash
set -e

RUNNUMBER=${1:-}
if [[ -z "$RUNNUMBER" ]]; then
    echo "Usage: $0 RUNNUMBER" >&2
    exit 1
fi

HCANAPATH="/group/c-kaonlt/hcana_14_05_26"
REPLAYPATH="${REPLAYPATH:-/group/c-kaonlt/USERS/${USER}/hallc_replay_lt}"
OUTPUT_DIR="ROOTfiles/Analysis/50k"
DBASE="DBASE/COIN/standard_PionLT_NoOffsets.database"
DATA_DIR="./cache_pionlt"

cd "$HCANAPATH"
source "$HCANAPATH/setup.sh"

cd "$REPLAYPATH"
export DB_DIR=DBASE
mkdir -p "$OUTPUT_DIR"

exec "$HCANAPATH/build/bin/hcana" -l -q -b \
    "SCRIPTS/SHMS/PRODUCTION/replay_production_shms_coin.C($RUNNUMBER,-1,0,\"$OUTPUT_DIR\",\"$DBASE\",\"$DATA_DIR\")"
