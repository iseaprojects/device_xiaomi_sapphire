# Installation — OrangeFox R12.0 for Redmi Note 13 4G (`sapphire` / `sapphiren`)

**Español:** [INSTALL_ES.md](INSTALL_ES.md) · Back to [README.md](README.md)

> **Back up first.** Save your current recovery image (and boot-chain partitions
> if this is your first time) and do not format `/data`. This recovery does not
> require wiping data and keeps encryption working.

## Requirements

- Unlocked bootloader and an existing custom recovery, or fastboot access.
- A backup of the boot-chain partitions (`boot`, `vendor_boot`, `dtbo`, `vbmeta`,
  `recovery`, `init_boot`) before flashing anything.
- Kernel, `vendor_boot` modules and `vendor_dlkm` from the **same build**. Never
  mix kernel stacks.

## Method A — From an existing OrangeFox/TWRP (recommended)

1. Copy `OrangeFox-R12.0-Unofficial-sapphire.zip` to the phone.
2. Boot the existing recovery and flash the ZIP as normal, with **no wipes**.
3. Reboot to recovery. The OrangeFox installer writes the image to the active
   slot's `recovery` partition and validates that the device is `sapphire` or
   `sapphiren`.

## Method B — From the bootloader with fastboot

Use `recovery-sapphire.img` (ramdisk-only, no kernel embedded). Check your active
slot and flash **only** that slot's `recovery` partition:

```bash
fastboot getvar current-slot          # for example: b
fastboot flash recovery_b recovery-sapphire.img
```

(Use `recovery_a` if the active slot is `_a`.)

- **Do not use `fastboot boot`** with this image: it is a ramdisk without a kernel
  and must boot with the phone's `boot` kernel and `vendor_boot`.
- Do not touch `boot`, `vendor_boot`, `dtbo`, `vbmeta` or `init_boot` to install
  this recovery.

After the first boot, let recovery finish starting; if touch does not respond at
first, wait for the `vendor_dlkm` modules to load.

## Restoring the previous recovery

```bash
fastboot flash recovery_b /path/to/your/recovery_b.img
```

## Troubleshooting

- **Bootloop at the logo / reboots to bootloader:** usually a kernel/module
  mismatch between `boot` and `vendor_boot`/`vendor_dlkm`, or a very different
  6.18 kernel with different module names. Flash matching `vendor_boot`/
  `vendor_dlkm` for that kernel (or restore your previous recovery) and
  regenerate the manifest for a new 6.18 kernel (see [TECHNICAL.md](TECHNICAL.md)).
- **Touch not responding:** confirm the kernel matches sapphire's
  `focaltech_ts_i2c.ko` and that `TW_LOAD_VENDOR_MODULES` loads the touch stack
  from `vendor_dlkm`. Do not load the generic `focaltech_fts_i2c.ko` (blocklisted
  in sapphire `vendor_dlkm`).
- **Battery capacity/temperature missing:** TWRP loads the battery authentication
  modules from `vendor_dlkm` at second stage; the QG profile cannot initialise if
  the kernel's `vendor_dlkm` lacks them.
- **ZIP fails to flash:** verify the file against `SHA256SUMS.txt`, confirm the
  phone is `sapphire`/`sapphiren` and check the active slot. The installer rejects
  other codenames.

When reporting an issue, include model/codename, kernel version/build
(`uname -a`), ROM, release hash and `/tmp/recovery.log` if possible.

## Known limitations

- **Unofficial** build signed with the OrangeFox tree's test keys; not an official
  OrangeFox release.
- The stage1 manifest targets major.minor **6.18** and FirstKernel 6.18 module
  names. It ships no binaries, but an exotic 6.18 kernel with an incompatible
  module set may require regenerating it.
- The stock 5.15 kernel path uses the phone's `vendor_boot` list; a full QEMU boot
  test was not possible because the stock kernel depends on real hardware (flat
  metadata path selection was verified). Community testing on stock/Lunaris is
  welcome.
- Supported devices: **sapphire/sapphiren** only. Do not use on `topaz`, `tapas`,
  `creek` or other models.
- This project does not modify the ROM or root the system; Magisk/ksud addons are
  OrangeFox's defaults. Always back up before flashing.
