#!/bin/bash

set -e

CLANG_FORMAT_FILE="./.clang-format"
# FORMAT_FILES=(
#     "SCRIPTS/COIN/PRODUCTION/FullReplay_KaonLT_Phys_Prod_updated.C"
#     "SCRIPTS/COIN/PRODUCTION/FullReplay_KaonLT_HeeP_Coin_updated.C"
#     "SCRIPTS/COIN/SCALERS/replay_coin_scalers_updated.C"
# )
mapfile -d '' -t FORMAT_FILES < <(find SCRIPTS/ -type f -name '*.C' -print0)

if [ ! -f "$CLANG_FORMAT_FILE" ]; then
    echo "Error: .clang-format file not found at '$CLANG_FORMAT_FILE'"
    exit 1
fi
echo "Using clang-format config: $CLANG_FORMAT_FILE"


for file in "${FORMAT_FILES[@]}"; do
    echo "Formatting file: $file"
    clang-format -i --style=file:"$CLANG_FORMAT_FILE" "$file"
done

echo
echo "✅ Formatting complete."
