# OrangeFox Recovery R12.0 — Community port for Redmi Note 13 4G (`sapphire` / `sapphiren`)

**Unofficial** OrangeFox recovery (base R12.1, internal release R12.0) for the
Xiaomi Redmi Note 13 4G (`sapphire` / `sapphiren`, SM6225-AD).

> **Sapphire project:** full dedicated device tree at
> `device/xiaomi/sapphire` (product `twrp_sapphire`, target
> `twrp_sapphire-eng`), for **sapphire / sapphiren** only (Xiaomi Redmi Note
> 13 4G; same hardware, NFC/non-NFC variant). The signed installer ZIP is
> configured for `sapphire` with `sapphiren` as accepted alias, and recovery
> identifies as **Sapphire Community Edition**. **Do not flash it on `topaz`,
> `tapas`, `creek` or other models.**

Documentación en español: [README_ES.md](README_ES.md) · Full credits:
[CREDITS.md](CREDITS.md).

---

## Project status

- **Type:** community, unofficial build (`Unofficial`).
- **Architecture:** recovery **without bundled `.ko` modules**. It uses the
  `vendor_boot` and `vendor_dlkm` modules installed on the phone, matching the
  kernel currently in `boot`.
- **Validated on real hardware (previous build with bundled modules, hash
  `0dd95a7d…`):** FBE pattern decryption, partition mounts, `/cache`
  backup/restore, ZIP flashing, MTP, ADB, display, touch, vibrator, flashlight
  and battery (`83% Charging 28°C`). Android 16 (Lunaris 3.14) booted normally
  afterwards.
- **Current community build (Sapphire Community Edition, full sapphire device
  tree, module-less):**
  - `recovery-sapphire.img` — SHA-256 `44428dc7…36e7` (104857600 bytes);
    ZIP `OrangeFox-R12.0-Unofficial-sapphire.zip` — SHA-256
    `2ab5946f…03b8` (62986275 bytes).
  - Built with the dedicated `device/xiaomi/sapphire` tree
    (`lunch twrp_sapphire-eng`), validated in QEMU aarch64 with the real
    FirstKernel 6.18.68 kernel and `vendor_boot` modules (both the currently
    broken and the fixed `modules.load.recovery` lists), plus ramdisk/installer
    audit: 0 `.ko`, credits at `/twres/credits.txt`, maintainer **IseaMan**
    compiled into recovery, `CREDITS.txt` in the ZIP and native installer
    `TARGET_DEVICE="sapphire"` / `TARGET_DEVICE_ALT="sapphiren"`.
  - The module-less base (same architecture, build `b760282e…` from the
    previous tree) was **tested on real sapphire hardware** with FirstKernel
    6.18.68: recovery booted with 224 modules (204 first-stage modules from the
    manifest and 20 from `vendor`/`vendor_dlkm`), battery `100% Charging 26.3°C`
    using QG profile `qbg-battery-profile-guanyu-5000mAh-new`,
    `focaltech_ts_i2c` + `xiaomi_touch_game` + `lct_tp` loaded with
    `/proc/tp_info` reporting `0x2f`, `/metadata` and `/cache` mounted, `/data`
    decrypted and mounted at `dm-14`, ADB root working, and Android 16 (Lunaris
    3.14) booted normally afterwards without touching `boot`/`vendor_boot`/
    `vendor_dlkm` or `/data`.
  - See `RELEASE-NOTES.md` for details.

---

## Features

- FBE / `metadata` decryption and F2FS `/data` encryption support (no data wipe
  or format required).
- A/B device support with `vendor_boot`, `init_boot`, `dtbo` and `vendor_dlkm`.
- ADB, MTP, sideload, USB OTG, microSD, fastbootd, backup/restore, ZIP and image
  flashing, OrangeFox app manager and addons.
- Sapphire display and touch support (`focaltech_ts_i2c`, firmware v0x2f).
- Battery/charging with sapphire's QG profile (`qcom-qpnp-qg` plus battery
  authentication modules).
- AIDL vibrator HAL and flashlight.
- Community credits inside recovery (**Settings → About → Credits**), maintainer
  **IseaMan** in About and `CREDITS.txt` at the root of the ZIP.

## What changes compared with the OrangeFox `topaz` base tree

1. **Zero `.ko` in the recovery ramdisk.** The 379 FirstKernel modules under
   `prebuilt/vendor/lib/modules/1.1/` and the two loose `.ko` files under
   `prebuilt/vendor_boot/` were removed. Recovery no longer ships binaries built
   for one specific kernel build; the installed kernel/ROM supplies the modules.
2. **First stage (`init`) from `vendor_boot`.** For 6.18 kernels the ramdisk only
   carries a **text-only manifest** at `/lib/modules/6.18/` (4 files, 0 `.ko`)
   whose `modules.dep` uses absolute `/lib/modules/<module>.ko` paths pointing to
   the real `.ko` files installed by `vendor_boot`. On stock 5.15 kernels that
   directory is ignored and the `vendor_boot` list is used directly.
3. **Second stage (TWRP) from `vendor_dlkm`.** `TW_LOAD_VENDOR_MODULES` loads
   sapphire hardware modules, including the 5 battery authentication modules
   (`battery_auth_class`, `auth_battery`, `ds28e30_verify`, `slg_verify`,
   `stick_verify`) and the touch stack (`focaltech_ts_i2c`, `lct_tp`,
   `xiaomi_touch_game`, `panel_event_notifier`, `miev`).
4. **Sapphire touch firmware.**
   `prebuilt/vendor/firmware/focaltech_ts_fw_samsung_ft3519t.bin` is the official
   sapphire firmware (version `0x2f`, 69008 bytes, SHA-256
   `71d109a91da619c94229d06e833e81f93e23851e7b7fdd851815d357d956f2eb`), extracted
   from Lunaris 3.14 `/odm/firmware/`. The topaz firmware is not used.
5. **Full sapphire device tree.** The tree lives at `device/xiaomi/sapphire`
   with product `twrp_sapphire` (`twrp_sapphire.mk` and `fox_sapphire.mk`),
   `AndroidProducts.mk` exposing `twrp_sapphire-user/userdebug/eng`,
   `vendorsetup.sh` (`FDEVICE="sapphire"`, `TARGET_DEVICE_ALT="sapphiren"`),
   `TARGET_OTA_ASSERT_DEVICE := sapphire,sapphiren`, `board-info.txt`
   (`require board=sapphire|sapphiren`), `Android.mk` and `unified-script.sh`
   limited to sapphire/sapphiren, and internal `libgptutils*.sapphire`
   libraries. The ZIP is natively named
   `OrangeFox-R12.0-Unofficial-sapphire.zip` with `TARGET_DEVICE="sapphire"`
   and `TARGET_DEVICE_ALT="sapphiren"`.
6. **Sapphire branding and credits.** Signed installer restricted to
   `sapphire`/`sapphiren`, maintainer `IseaMan` in About, community credits at
   `/twres/credits.txt` (IseaMan, AI agents, Angel, OrangeFox/TWRP base and
   community) and `CREDITS.txt` at the root of the ZIP. The
   `tools/orangefox_sapphire_branding.sh` callback installs the credits during
   the build.
7. **`BoardConfig.mk`, `fox_sapphire.mk`, `recovery.fstab`, `twrp.flags` and
   DTB/DTBO are unchanged** (only `ro.display.series` in `system.prop` is
   updated to `Redmi Note 13 4G`).

Full technical notes (Spanish): [FIRSTKERNEL-6.18-PORT.md](FIRSTKERNEL-6.18-PORT.md).

---

## Requirements and compatibility

| Kernel / ROM in `boot` + `vendor_boot` | Status | Notes |
|---|---|---|
| **FirstKernel 6.18.x** (`Angelpro09xd/FirstKernel-4-Sapphire`), including current 6.18.68 builds | Works out of the box | The `/lib/modules/6.18/` manifest fixes FirstKernel's recovery stage1 list and TWRP loads the rest from `vendor_dlkm`. |
| **FirstKernel 6.18.x with the kernel patch applied** | Works | The manifest stays valid and removes the dependency on `vendor_boot`'s recovery list. |
| **Stock 5.15 kernel** (HyperOS / Lunaris 3.14 or stock-based ROMs) | Compatible | The 6.18 manifest is ignored; the stock `vendor_boot` modules are used. Community reports welcome. |
| Other custom 6.18 kernels | Depends on module names | FirstKernel-derived kernels usually match. If the module set changed, regenerate the manifest with `tools/gen_stage1_manifest.py`. |
| A 5.15 kernel with FirstKernel modules, or a 6.18 kernel with `vendor_boot`/`vendor_dlkm` from another build | **Not compatible** | Never mix kernel stacks: `vermagic` and modversion CRCs must match across `boot`, `vendor_boot` and `vendor_dlkm`. |

General requirements:

- Unlocked bootloader and an existing custom recovery (or fastboot access).
- A backup of the boot-chain partitions (`boot`, `vendor_boot`, `dtbo`,
  `vbmeta`, `recovery`, `init_boot`) before flashing anything.
- Kernel, `vendor_boot` modules and `vendor_dlkm` must come from the **same
  build**.

---

## Installation

> **Back up first.** Save your current recovery image (and boot-chain partitions
> if this is your first time) and do not format `/data`. This recovery does not
> require wiping data and keeps encryption working.

### Method A — From an existing OrangeFox/TWRP (recommended)

1. Copy the release ZIP to the phone.
2. Boot the existing recovery and flash
   `OrangeFox-R12.0-Unofficial-sapphire-community.zip` as a normal ZIP, with
   **no wipes**.
3. Reboot to recovery. The OrangeFox installer writes the image to the active
   slot's `recovery` partition. The ZIP validates that the device is `sapphire`
   or `sapphiren`.

### Method B — From the bootloader with fastboot

Use `recovery-sapphire-community.img` (ramdisk-only, no kernel embedded). Check
your active slot and flash **only** that slot's `recovery` partition:

```bash
fastboot getvar current-slot          # for example: b
fastboot flash recovery_b recovery-sapphire-community.img
```

(Use `recovery_a` if the active slot is `_a`.)

- **Do not use `fastboot boot`** with this image: it is a ramdisk without a
  kernel and must boot with the phone's `boot` kernel and `vendor_boot`.
- Do not touch `boot`, `vendor_boot`, `dtbo`, `vbmeta` or `init_boot` to install
  this recovery.

### Restoring the previous recovery

```bash
fastboot flash recovery_b /path/to/your/recovery_b.img
```

---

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
  authentication, USB, display, camera, vibrator, etc.).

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

---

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

- `recovery.img` (image for the `recovery` partition, no kernel).
- `OrangeFox-R12.0-Unofficial-sapphire.zip` (installer signed with the tree's
  test keys; it already includes `CREDITS.txt`, maintainer `IseaMan` and the
  installer restricted to `sapphire`/`sapphiren`).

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

---

## Troubleshooting

- **Bootloop at the logo / reboots to bootloader:** usually a kernel/module
  mismatch between `boot` and `vendor_boot`/`vendor_dlkm`, or a very different
  6.18 kernel with different module names. Flash matching `vendor_boot`/
  `vendor_dlkm` for that kernel (or restore your previous recovery) and
  regenerate the manifest for a new 6.18 kernel.
- **Touch not responding:** confirm the kernel matches sapphire's
  `focaltech_ts_i2c.ko` and that `TW_LOAD_VENDOR_MODULES` loads the touch stack
  from `vendor_dlkm`. Do not load the generic `focaltech_fts_i2c.ko` (blocklisted
  in sapphire `vendor_dlkm`).
- **Battery capacity/temperature missing:** TWRP loads the battery
  authentication modules from `vendor_dlkm` at second stage; the QG profile
  cannot initialise if the kernel's `vendor_dlkm` lacks them.
- **ZIP fails to flash:** verify the file against `SHA256SUMS.txt`, confirm the
  phone is `sapphire`/`sapphiren` and check the active slot. The installer
  rejects other codenames.

When reporting an issue, include model/codename, kernel version/build
(`uname -a`), ROM, release hash and `/tmp/recovery.log` if possible.

---

## Known limitations

- **Unofficial** build signed with the OrangeFox tree's test keys; not an
  official OrangeFox release.
- The stage1 manifest targets major.minor **6.18** and FirstKernel 6.18 module
  names. It ships no binaries, but an exotic 6.18 kernel with an incompatible
  module set may require regenerating it.
- The stock 5.15 kernel path uses the phone's `vendor_boot` list; a full QEMU
  boot test was not possible because the stock kernel depends on real hardware
  (flat metadata path selection was verified). Community testing on stock/Lunaris
  is welcome.
- The device tree is `device/xiaomi/sapphire` and the build target is
  `twrp_sapphire-eng`; it supports **sapphire/sapphiren** only. Do not use it on
  `topaz`, `tapas`, `creek` or other models.
- This project does not modify the ROM or root the system; Magisk/ksud addons are
  OrangeFox's defaults. Always back up before flashing.

---

## Credits and licenses

Full list in [CREDITS.md](CREDITS.md).

- **IseaMan (`iseaprojects`)** — sapphire port, dedicated
  `device/xiaomi/sapphire` device tree, module-less recovery integration, 6.18
  manifest, testing, documentation, builds and maintenance.
- **AI agents** — **Claude (Anthropic)** for the module-less community design
  review; **OpenCode AI agents** for engineering assistance, 6.18 bootloop
  debugging, QEMU validation, manifest generation and documentation.
- **Angel (`Angelpro09xd`)** — [FirstKernel-4-Sapphire](https://github.com/Angelpro09xd/FirstKernel-4-Sapphire),
  sapphire 6.18 kernel, AnyKernel3 ZIP and technical help during the port.
- **OrangeFox Recovery Project** — recovery, UI, installer and OrangeFox base
  tree (`device/xiaomi/topaz` in the original base); MrYacha, fordownloads,
  DarthJabba9, Ctapchuk and contributors.
- **TeamWin Recovery Project (TWRP)** — technical base and contributors.
- **Darth9 / OrangeFox topaz tree** and **chickendrop89** — original
  `orangefox_device_xiaomi_tapas` tree.
- **Lunaris 3.14** — reference stock ROM for touch firmware and
  `vendor_boot`/`vendor_dlkm` module metadata.
- **Allenbv** and the sapphire community — support and testing contributions.

Device tree and scripts in this repository are distributed under
**GPL-3.0-or-later**, consistent with OrangeFox. Proprietary Xiaomi/third-party
blobs retain their original licenses. FirstKernel is GPL-2.0; if you redistribute
a patched ZIP, link to the corresponding kernel source.

Repository: [iseaprojects/device_xiaomi_sapphire](https://github.com/iseaprojects/device_xiaomi_sapphire)
