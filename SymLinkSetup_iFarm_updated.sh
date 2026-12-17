#!/bin/bash

# stupid script to patch the crazy replay structure design.

ln -s /cache/hallc/spring17/raw cache
ln -s /cache/hallc/c-pionlt/analysis cache_pionlt

VOLATILE="/lustre24/expphy/volatile/hallc/c-kaonlt/${USER}"
REPLAY_OUT="${VOLATILE}/KaonLT_analysis/Replay"

# Create the real output directories on volatile storage
mkdir -p "${REPLAY_OUT}/REPORT_OUTPUT"
mkdir -p "${REPLAY_OUT}/ROOTfiles"





CREATEDIRS=(
    "${REPLAY_OUT}/ROOTfiles/Analysis/HeeP"
    "${REPLAY_OUT}/ROOTfiles/Analysis/Lumi"
    "${REPLAY_OUT}/ROOTfiles/Analysis/PionLT"
    "${REPLAY_OUT}/ROOTfiles/Analysis/KaonLT"
    "${REPLAY_OUT}/ROOTfiles/Analysis/PID"
    "${REPLAY_OUT}/ROOTfiles/Analysis/Optics"
    "${REPLAY_OUT}/ROOTfiles/Analysis/General"
    "${REPLAY_OUT}/ROOTfiles/Calib/Hodo"
    "${REPLAY_OUT}/ROOTfiles/Calib/DC"
    "${REPLAY_OUT}/ROOTfiles/Calib/Cal"
    "${REPLAY_OUT}/ROOTfiles/Calib/HGC"
    "${REPLAY_OUT}/ROOTfiles/Calib/Aero"
    "${REPLAY_OUT}/ROOTfiles/Calib/NGC"
    "${REPLAY_OUT}/ROOTfiles/Calib/General"
    "${REPLAY_OUT}/ROOTfiles/Calib/Timing"
    "${REPLAY_OUT}/ROOTfiles/Scalers/bcmCalibRuns"

    "${REPLAY_OUT}/OUTPUT/Analysis/HeeP"
    "${REPLAY_OUT}/OUTPUT/Analysis/Lumi"
    "${REPLAY_OUT}/OUTPUT/Analysis/PionLT"
    "${REPLAY_OUT}/OUTPUT/Analysis/KaonLT"
    "${REPLAY_OUT}/OUTPUT/Analysis/PID"
    "${REPLAY_OUT}/OUTPUT/Analysis/Optics"
    "${REPLAY_OUT}/OUTPUT/Analysis/General"
    "${REPLAY_OUT}/OUTPUT/Calib/Hodo"
    "${REPLAY_OUT}/OUTPUT/Calib/DC"
    "${REPLAY_OUT}/OUTPUT/Calib/Cal"
    "${REPLAY_OUT}/OUTPUT/Calib/HGC"
    "${REPLAY_OUT}/OUTPUT/Calib/Aero"
    "${REPLAY_OUT}/OUTPUT/Calib/NGC"
    "${REPLAY_OUT}/OUTPUT/Calib/General"
    "${REPLAY_OUT}/OUTPUT/Calib/Timing"
    "${REPLAY_OUT}/OUTPUT/Scalers"

    "${REPLAY_OUT}/REPORT_OUTPUT/Analysis/HeeP"
    "${REPLAY_OUT}/REPORT_OUTPUT/Analysis/Lumi"
    "${REPLAY_OUT}/REPORT_OUTPUT/Analysis/PionLT"
    "${REPLAY_OUT}/REPORT_OUTPUT/Analysis/KaonLT"
    "${REPLAY_OUT}/REPORT_OUTPUT/Analysis/PID"
    "${REPLAY_OUT}/REPORT_OUTPUT/Analysis/Optics"
    "${REPLAY_OUT}/REPORT_OUTPUT/Analysis/General"
    "${REPLAY_OUT}/REPORT_OUTPUT/Calib/Hodo"
    "${REPLAY_OUT}/REPORT_OUTPUT/Calib/DC"
    "${REPLAY_OUT}/REPORT_OUTPUT/Calib/Cal"
    "${REPLAY_OUT}/REPORT_OUTPUT/Calib/HGC"
    "${REPLAY_OUT}/REPORT_OUTPUT/Calib/Aero"
    "${REPLAY_OUT}/REPORT_OUTPUT/Calib/NGC"
    "${REPLAY_OUT}/REPORT_OUTPUT/Calib/General"
    "${REPLAY_OUT}/REPORT_OUTPUT/Calib/Timing"
    "${REPLAY_OUT}/REPORT_OUTPUT/Scalers"

    "${REPLAY_OUT}/HISTOGRAMS/Analysis/HeeP"
    "${REPLAY_OUT}/HISTOGRAMS/Analysis/Lumi"
    "${REPLAY_OUT}/HISTOGRAMS/Analysis/PionLT"
    "${REPLAY_OUT}/HISTOGRAMS/Analysis/KaonLT"
    "${REPLAY_OUT}/HISTOGRAMS/Analysis/PID"
    "${REPLAY_OUT}/HISTOGRAMS/Analysis/Optics"
    "${REPLAY_OUT}/HISTOGRAMS/Analysis/General"
    "${REPLAY_OUT}/HISTOGRAMS/Calib/Hodo"
    "${REPLAY_OUT}/HISTOGRAMS/Calib/DC"
    "${REPLAY_OUT}/HISTOGRAMS/Calib/Cal"
    "${REPLAY_OUT}/HISTOGRAMS/Calib/HGC"
    "${REPLAY_OUT}/HISTOGRAMS/Calib/Aero"
    "${REPLAY_OUT}/HISTOGRAMS/Calib/NGC"
    "${REPLAY_OUT}/HISTOGRAMS/Calib/General"
    "${REPLAY_OUT}/HISTOGRAMS/Calib/Timing"
    "${REPLAY_OUT}/HISTOGRAMS/Scalers"
)

for dir in "${CREATEDIRS[@]}"; do
    if [ ! -d "$dir" ]; then
        mkdir -p "$dir"
    fi
done



# Create links in the current directory.
# -T forces REPORT_OUTPUT/ROOTfiles to be treated as link names,
# not as directories to put links inside.
ln -sfnT "${REPLAY_OUT}/REPORT_OUTPUT" REPORT_OUTPUT
ln -sfnT "${REPLAY_OUT}/ROOTfiles" ROOTfiles


