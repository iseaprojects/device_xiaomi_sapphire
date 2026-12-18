# Technical notes & building — OrangeFox R12.0 for Redmi Note 13 4G

Back to [README.md](README.md) · Installation: [INSTALL.md](INSTALL.md) ·
Technical history (Spanish): [FIRSTKERNEL-6.18-PORT.md](FIRSTKERNEL-6.18-PORT.md)

## How the module-less recovery works

Android first-stage `init` looks for modules in:

1. A versioned directory `/lib/modules/<major>.<minor>` matching the running
   kernel.
2. Otherwise, the flat `/lib/modules` directory supplied by `vendor_boot`.

This recovery ships **no `.ko` at all**:

- For **6.18** kernels, `prebuilt/stage1-manifest-6.18/` is installed into the
  ramdisk as `/lib/modules/6.18/`. It has only `modules.load.recovery`,
  `modules.dep`, `modules.softdep` and `modules.blocklist`. `modules.dep` uses
  absolute `/lib/modules/foo.ko: …` paths so `libmodprobe` loads the real regular
  files from the installed `vendor_boot`. The load list drops `xiaomi_touch.ko`
  and `focaltech_fts_i2c.ko`, which collide with `xiaomi_touch_game.ko` /
  `focaltech_ts_i2c.ko` in current FirstKernel 6.18 builds and bootloop recovery.
- For **5.15** (stock) kernels the `6.18` directory does not match and `init`
  uses the stock `vendor_boot` flat `/lib/modules`.
- At **second stage**, TWRP mounts `/vendor` and `/vendor_dlkm` and loads the
  `TW_LOAD_VENDOR_MODULES` list from `device.mk` (touch, battery, battery
  authentication, USB, display, camera, vibrator, etc.), including the 5 battery
  authentication modules (`battery_auth_class`, `auth_battery`, `ds28e30_verify`,
  `slg_verify`, `stick_verify`) and sapphire's touch stack (`focaltech_ts_i2c`,
  `lct_tp`, `xiaomi_touch_game`, `panel_event_notifier`, `miev`).

### Why the 6.18 manifest exists

FirstKernel 6.18's current `stage1` `modules.load.recovery` lists both
`xiaomi_touch.ko` and `xiaomi_touch_game.ko`, which export the same symbols with
different modversion CRCs. Strict first-stage init aborts with
`exports duplicate symbol get_xiaomi_touch_class` and recovery bootloops at the
logo. FirstKernel's `vendor_boot` stage1 also lacks the 5 battery authentication
modules (those live in `vendor_dlkm` and TWRP loads them at second stage).

The manifest solves both recovery-side **without modifying the kernel or
`vendor_boot`** and without bundling `.ko` files. An upstream patch for
FirstKernel is available at
[`kernel-patches/firstkernel-6.18-stage1-touch-fix.patch`](kernel-patches/firstkernel-6.18-stage1-touch-fix.patch),
plus an optional script to patch a downloaded AnyKernel3 ZIP at
[`tools/patch_firstkernel_ak3.py`](tools/patch_firstkernel_ak3.py). Neither is
required to use this recovery.

### Regenerating the manifest

If a newer FirstKernel 6.18 build changes the `stage1` module set:

```bash
python3 tools/gen_stage1_manifest.py /path/to/lib/modules prebuilt/stage1-manifest-6.18
# Defaults drop xiaomi_touch.ko and focaltech_fts_i2c.ko; use --drop/--blocklist to adjust.
```

The tool reads metadata only and never copies a `.ko`.

## Compatibility

| Kernel / ROM in `boot` + `vendor_boot` | Status | Notes |
|---|---|---|
| **FirstKernel 6.18.x** (`Angelpro09xd/FirstKernel-4-Sapphire`), including current 6.18.68 builds | Works out of the box | The `/lib/modules/6.18/` manifest fixes FirstKernel's recovery stage1 list and TWRP loads the rest from `vendor_dlkm`. |
| **FirstKernel 6.18.x with the kernel patch applied** | Works | The manifest stays valid and removes the dependency on `vendor_boot`'s recovery list. |
| **Stock 5.15 kernel** (HyperOS / Lunaris 3.14 or stock-based ROMs) | Compatible | The 6.18 manifest is ignored; the stock `vendor_boot` modules are used. Community reports welcome. |
| Other custom 6.18 kernels | Depends on module names | FirstKernel-derived kernels usually match. If the module set changed, regenerate the manifest. |
| A 5.15 kernel with FirstKernel modules, or a 6.18 kernel with `vendor_boot`/`vendor_dlkm` from another build | **Not compatible** | Never mix kernel stacks: `vermagic` and modversion CRCs must match across `boot`, `vendor_boot` and `vendor_dlkm`. |

## Differences from the OrangeFox `topaz` base tree

- **Zero `.ko` in the ramdisk:** the 379 bundled FirstKernel modules and the two
  loose `.ko` files from the old base tree were removed.
- **Sapphire touch firmware:**
  `prebuilt/vendor/firmware/focaltech_ts_fw_samsung_ft3519t.bin` (version `0x2f`,
  69008 bytes, SHA-256
  `71d109a91da619c94229d06e833e81f93e23851e7b7fdd851815d357d956f2eb`),
  extracted from Lunaris 3.14 `/odm/firmware/`.
- **Full sapphire device tree:** `device/xiaomi/sapphire`, product
  `twrp_sapphire` (`twrp_sapphire.mk`, `fox_sapphire.mk`),
  `TARGET_OTA_ASSERT_DEVICE := sapphire,sapphiren`, `board-info.txt` with
  `require board=sapphire|sapphiren`, `unified-script.sh` limited to
  sapphire/sapphiren and internal `libgptutils*.sapphire` libraries. The ZIP is
  natively named `OrangeFox-R12.0-Unofficial-sapphire.zip` with
  `FOX_DEVICE="sapphire"` and installer `TARGET_DEVICE="sapphire"` /
  `TARGET_DEVICE_ALT="sapphiren"`.
- **Branding and credits:** maintainer `OF_MAINTAINER := IseaMan` in `device.mk`,
  credits installed to `/twres/credits.txt` and `CREDITS.txt` added to the ZIP by
  `tools/orangefox_sapphire_branding.sh` (build callback).
- **Mostly unchanged:** `BoardConfig.mk`, `fox_sapphire.mk`, `recovery.fstab`,
  `twrp.flags` and DTB/DTBO; only `ro.display.series` in `system.prop` was
  updated to `Redmi Note 13 4G`.

## Building

Requirements: OrangeFox `fox_12.1` tree on Linux/WSL2 ext4 (not `/mnt/c`) and
this device tree at `device/xiaomi/sapphire`.

```bash
cd ~/ofox/fox_12.1
source build/envsetup.sh
lunch twrp_sapphire-eng
mka adbd recoveryimage
```

Outputs in `out/target/product/sapphire/`:

- `recovery.img` — image for the `recovery` partition, no kernel.
- `OrangeFox-R12.0-Unofficial-sapphire.zip` — installer signed with the tree's
  test keys; it already includes `CREDITS.txt`, maintainer `IseaMan` and the
  installer restricted to `sapphire`/`sapphiren`.

For the community release:

```bash
cp out/target/product/sapphire/recovery.img recovery-sapphire.img
sha256sum recovery-sapphire.img \
          out/target/product/sapphire/OrangeFox-R12.0-Unofficial-sapphire.zip \
          > SHA256SUMS.txt
```

The build uses `tools/orangefox_sapphire_branding.sh` through
`FOX_LOCAL_CALLBACK_SCRIPT` (exported in `vendorsetup.sh`) to copy
`prebuilt/credits.txt` into the ramdisk and `CREDITS.txt` into the ZIP; product
and installer branding are native to sapphire. If you change `prebuilt/` files
(credits, firmware, manifest), force a rebuild by clearing the prebuilt
timestamp and ramdisks:

```bash
O=out/target/product/sapphire
rm -f "$O/recovery/root/miui_prebuilt-timestamp" \
      "$O/obj/FAKE/miui_prebuilt_intermediates/miui_prebuilt-timestamp" \
      "$O/ramdisk-recovery.cpio" "$O/ramdisk-recovery.img" \
      "$O/recovery.img" "$O/OrangeFox-R12.0-Unofficial-sapphire.zip"
mka adbd recoveryimage
```
