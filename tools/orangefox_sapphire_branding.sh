#!/bin/bash
#
# OrangeFox sapphire community branding callback.
#
# Invoked by vendor/recovery/OrangeFox_vendor.sh through
# FOX_LOCAL_CALLBACK_SCRIPT (exported in device/xiaomi/sapphire/vendorsetup.sh):
#   --first-call <ramdisk> : install community credits in /twres/credits.txt
#   --last-call  <zipdir>  : add CREDITS.txt to the ZIP before it is signed.
#
# The installer's TARGET_DEVICE="sapphire" / TARGET_DEVICE_ALT="sapphiren"
# come natively from the twrp_sapphire product (FOX_DEVICE=sapphire) and
# vendorsetup.sh (TARGET_DEVICE_ALT="sapphiren").
#
set -euo pipefail

TARGET_DIR="${1:-}"
MODE="${2:-}"

if [ -z "$TARGET_DIR" ] || [ -z "$MODE" ]; then
    echo "usage: $0 <directory> --first-call|--last-call" >&2
    exit 1
fi

DEVICE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CREDITS="$DEVICE_DIR/prebuilt/credits.txt"

if [ ! -f "$CREDITS" ]; then
    echo "-- [sapphire] WARNING: $CREDITS not found" >&2
    exit 0
fi

case "$MODE" in
    --first-call)
        if [ -d "$TARGET_DIR/twres" ]; then
            cp -f "$CREDITS" "$TARGET_DIR/twres/credits.txt"
            echo "-- [sapphire] Installed community credits in /twres/credits.txt"
        fi
        ;;
    --last-call)
        cp -f "$CREDITS" "$TARGET_DIR/CREDITS.txt"
        echo "-- [sapphire] Added CREDITS.txt to the ZIP root"
        ;;
    *)
        echo "unknown mode: $MODE" >&2
        exit 1
        ;;
esac
