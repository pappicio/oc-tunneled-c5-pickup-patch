#!/bin/bash
set -euo pipefail

OC_ID="oc-c5-pickup-patch"
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/scripts/lib.sh"

FILE="oc_c5_pickup_patch.py"
REPO="$KLIPPER_DIR"
DST_REL="klippy/extras/oc_c5_pickup_patch.py"
SERVICE="klipper"
MAIN_CFG="printer.cfg"
CFG_FILE="my-printer.cfg"
SECTION="oc_c5_pickup_patch"

[ ! -f "$CONFIG_DIR/$CFG_FILE" ] || run_as_owner python3 "$SCRIPT_DIR/scripts/cfgtool.py" remove-section "$CONFIG_DIR/$CFG_FILE" "$SECTION" "$OC_ID"
echo "$OC_ID removed. The shared [include my-printer.cfg] line was left in place."
