#!/usr/bin/env python3
"""Fix the FirstKernel 6.18 AK3 stage1 recovery module list for sapphire.

The FirstKernel 6.18 CI AnyKernel3 zip ships a recovery stage1 list that seeds
both xiaomi_touch.ko and xiaomi_touch_game.ko (and the generic
focaltech_fts_i2c.ko). On sapphire the duplicate exported symbols make the
strict first-stage loader abort and recovery bootloops.

This tool rewrites stage1_modules.tar.gz inside a FirstKernel AK3 zip so the
recovery load list no longer contains xiaomi_touch.ko or focaltech_fts_i2c.ko.
The module binaries stay in the archive; the installed vendor_boot modules and
TWRP's TW_LOAD_VENDOR_MODULES handle the real sapphire touch stack.

Usage:
    python3 patch_firstkernel_ak3.py INPUT.zip OUTPUT.zip
"""

import io
import os
import sys
import tarfile
import tempfile
import zipfile

REMOVE = {"xiaomi_touch.ko", "focaltech_fts_i2c.ko"}


def patch_stage1_tar(data: bytes) -> bytes:
    src_buf = io.BytesIO(data)
    dst_buf = io.BytesIO()
    found_list = False
    with tarfile.open(fileobj=src_buf, mode="r:gz") as src, tarfile.open(
        fileobj=dst_buf, mode="w:gz", format=tarfile.PAX_FORMAT
    ) as dst:
        for member in src.getmembers():
            f = src.extractfile(member) if member.isfile() else None
            if member.name.lstrip("./") == "modules.load.recovery" and f is not None:
                found_list = True
                text = f.read().decode("utf-8")
                lines = text.splitlines(keepends=True)
                kept = [l for l in lines if l.strip() not in REMOVE]
                removed = len(lines) - len(kept)
                print(f"modules.load.recovery: {len(lines)} -> {len(kept)} entries (removed {removed})")
                if removed == 0:
                    print("warning: conflicting entries were not present (already fixed?)")
                payload = "".join(kept).encode("utf-8")
                member.size = len(payload)
                dst.addfile(member, io.BytesIO(payload))
            else:
                if f is not None:
                    payload = f.read()
                    # Preserve member metadata as stored in the archive.
                    dst.addfile(member, io.BytesIO(payload))
                else:
                    dst.addfile(member)
    if not found_list:
        raise SystemExit("modules.load.recovery not found in stage1_modules.tar.gz")
    return dst_buf.getvalue()


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    in_zip, out_zip = sys.argv[1], sys.argv[2]
    if os.path.abspath(in_zip) == os.path.abspath(out_zip):
        raise SystemExit("Input and output zip must be different files")
    tmp_stage1 = None
    with zipfile.ZipFile(in_zip, "r") as zin:
        try:
            info = zin.getinfo("stage1_modules.tar.gz")
        except KeyError:
            raise SystemExit("stage1_modules.tar.gz not found in input zip")
        with tempfile.NamedTemporaryFile(delete=False) as tf:
            tf.write(patch_stage1_tar(zin.read(info)))
            tmp_stage1 = tf.name
        with zipfile.ZipFile(out_zip, "w") as zout:
            for item in zin.infolist():
                if item.filename == "stage1_modules.tar.gz":
                    zout.write(tmp_stage1, item.filename, compress_type=item.compress_type)
                else:
                    data = zin.read(item.filename)
                    zout.writestr(item, data)
    os.unlink(tmp_stage1)
    print(f"Wrote {out_zip}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
