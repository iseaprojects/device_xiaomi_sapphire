#!/bin/bash
#
# OrangeFox sapphire community branding callback.
#
# Invoked by vendor/recovery/OrangeFox_vendor.sh through
# FOX_LOCAL_CALLBACK_SCRIPT (exported in device/xiaomi/topaz/vendorsetup.sh):
#   --first-call <ramdisk> : install community credits in /twres/credits.txt
#   --last-call  <zipdir>  : add CREDITS.txt and brand the installer for
#                            sapphire / sapphiren before the ZIP is signed.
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
        UB="$TARGET_DIR/META-INF/com/google/android/update-binary"
        if [ -f "$UB" ]; then
            sed -i -e 's|^TARGET_DEVICE=.*|TARGET_DEVICE="sapphire"|' \
                   -e 's|^TARGET_DEVICE_ALT=.*|TARGET_DEVICE_ALT="sapphire,sapphiren"|' "$UB"
        fi
        echo "-- [sapphire] Added CREDITS.txt and branded installer for sapphire/sapphiren"
        ;;
    *)
        echo "unknown mode: $MODE" >&2
        exit 1
        ;;
esac
