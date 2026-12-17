#!/usr/bin/env python3
"""Generate a module-less first-stage manifest for OrangeFox recovery.

Android first-stage init (libmodprobe) can load a versioned kernel module
directory such as /lib/modules/6.18 instead of the flat vendor_boot
/lib/modules directory. This tool builds that directory from a vendor_boot
stage1 metadata dump WITHOUT copying any .ko file: modules.dep points at the
runtime flat vendor_boot files using absolute /lib/modules/<name>.ko paths.

Use it to refresh prebuilt/stage1-manifest-6.18/ when FirstKernel 6.18 changes
its stage1 module set. The output contains only text metadata.

Example:
    python3 tools/gen_stage1_manifest.py /path/to/vendor_boot/lib/modules \\
        prebuilt/stage1-manifest-6.18

The source directory only needs modules.load.recovery, modules.dep and
(optionally) modules.softdep; the .ko files do not need to be present.
"""

import argparse
import os
import shutil
import sys
from pathlib import Path

DEFAULT_DROP = ("xiaomi_touch.ko", "focaltech_fts_i2c.ko")
DEFAULT_BLOCKLIST = ("xiaomi_touch", "focaltech_fts_i2c")


def die(msg: str) -> "NoReturn":
    print(f"error: {msg}", file=sys.stderr)
    raise SystemExit(1)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source", type=Path, help="directory with vendor_boot stage1 metadata")
    ap.add_argument("output", type=Path, help="output manifest directory")
    ap.add_argument(
        "--drop",
        action="append",
        default=None,
        metavar="MODULE.ko",
        help="module file name to remove from the recovery load list (repeatable; "
        f"default: {' '.join(DEFAULT_DROP)})",
    )
    ap.add_argument(
        "--blocklist",
        action="append",
        default=None,
        metavar="MODULE",
        help="canonical module name to blocklist (repeatable; "
        f"default: {' '.join(DEFAULT_BLOCKLIST)})",
    )
    ap.add_argument(
        "--prefix",
        default="/lib/modules",
        help="runtime directory holding the flat vendor_boot modules (default: /lib/modules)",
    )
    args = ap.parse_args()

    src = args.source
    out = args.output
    load_path = src / "modules.load.recovery"
    dep_path = src / "modules.dep"
    soft_path = src / "modules.softdep"
    if not load_path.is_file():
        die(f"missing {load_path}")
    if not dep_path.is_file():
        die(f"missing {dep_path}")

    drop = set(args.drop) if args.drop is not None else set(DEFAULT_DROP)
    blocklist = list(args.blocklist) if args.blocklist is not None else list(DEFAULT_BLOCKLIST)
    prefix = args.prefix.rstrip("/")

    load = []
    for raw in load_path.read_text().splitlines():
        name = raw.strip()
        if not name or name.startswith("#"):
            continue
        if name in drop:
            continue
        if not name.endswith(".ko"):
            die(f"unexpected entry in {load_path}: {name!r}")
        load.append(name)
    if not load:
        die("recovery load list is empty after drops")
    if len(set(load)) != len(load):
        die("duplicate entries in recovery load list")

    # Parse the dependency graph from the vendor_boot metadata.
    all_deps = {}
    for raw in dep_path.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        left, sep, right = line.partition(":")
        if not sep:
            die(f"malformed modules.dep line: {line!r}")
        mod = os.path.basename(left.strip())
        deps = [os.path.basename(tok) for tok in right.split()]
        all_deps[mod] = deps

    # Compute dependency closure so modules pulled in automatically also have
    # a modules.dep entry pointing at a runtime file.
    closure = set()
    stack = list(load)
    while stack:
        mod = stack.pop()
        if mod in closure:
            continue
        if mod not in all_deps:
            die(f"module {mod} is not present in {dep_path}")
        closure.add(mod)
        for dep in all_deps[mod]:
            if dep not in all_deps:
                die(f"module {mod} depends on {dep}, which is not in {dep_path}")
            stack.append(dep)

    dep_lines = []
    for mod in sorted(closure):
        deps = all_deps[mod]
        entry = f"{prefix}/{mod}:"
        if deps:
            entry += " " + " ".join(f"{prefix}/{d}" for d in deps)
        dep_lines.append(entry)

    if out.exists():
        if out.is_dir():
            shutil.rmtree(out)
        else:
            out.unlink()
    out.mkdir(parents=True)

    (out / "modules.load.recovery").write_text("\n".join(load) + "\n")
    (out / "modules.dep").write_text("\n".join(dep_lines) + "\n")
    if soft_path.is_file():
        (out / "modules.softdep").write_text(soft_path.read_text())
    if blocklist:
        canonical = []
        for name in blocklist:
            name = os.path.basename(name)
            if name.endswith(".ko"):
                name = name[:-3]
            canonical.append(name.replace("-", "_"))
        (out / "modules.blocklist").write_text(
            "".join(f"blocklist {name}\n" for name in canonical)
        )

    produced = sorted(p.name for p in out.iterdir())
    if any(name.endswith(".ko") for name in produced):
        die("internal error: .ko file produced in manifest directory")
    print(f"manifest written to {out}")
    print(f"  load entries: {len(load)} (dropped: {', '.join(sorted(drop)) or 'none'})")
    print(f"  dependency closure: {len(closure)} modules")
    print(f"  files: {', '.join(produced)}")
    print(f"  .ko files: 0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
