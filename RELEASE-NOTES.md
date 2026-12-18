# OrangeFox R12.0 Unofficial · sapphire — Sapphire Community Edition

**Release date:** 2026-12-17
**Device:** Xiaomi Redmi Note 13 4G (`sapphire` / `sapphiren`, SM6225-AD)
**Device tree:** `device/xiaomi/sapphire` · target `twrp_sapphire-eng` · branch `sapphire`

Unofficial OrangeFox R12.0 recovery for sapphire/sapphiren with a dedicated
device tree and no bundled `.ko` modules.

## Downloads

| File | Size | SHA-256 |
|---|---:|---|
| `OrangeFox-R12.0-Unofficial-sapphire.zip` | 62986275 bytes | `2ab5946ff985a521f230014b5d909c2882fadbc26ab4fa89f57b565b7d8e03b8` |
| `recovery-sapphire.img` | 104857600 bytes | `44428dc778bc61ca86ea5b47b2aa5a454d4dea2b5f1528719a45ba54993336e7` |

## Highlights

- Full sapphire/sapphiren device tree (`device/xiaomi/sapphire`, product `twrp_sapphire`); native signed ZIP with `TARGET_DEVICE="sapphire"` / `TARGET_DEVICE_ALT="sapphiren"`.
- Module-less recovery: text-only FirstKernel 6.18 stage1 manifest at `/lib/modules/6.18/`; TWRP loads hardware modules from `vendor_dlkm`.
- Sapphire touch firmware v0x2f, battery authentication and QG profile modules.
- Credits inside recovery (**Settings → About → Credits**), maintainer **IseaMan** in About and `CREDITS.txt` at the ZIP root.
- Works with FirstKernel 6.18.x and stock 5.15 kernels (matching kernel stacks only).

## Installation

1. Back up your current recovery (and boot-chain partitions if needed); do not wipe `/data`.
2. From an existing OrangeFox/TWRP: flash `OrangeFox-R12.0-Unofficial-sapphire.zip` with no wipes, then reboot to recovery.
3. Or from the bootloader: `fastboot flash recovery_b recovery-sapphire.img` (use `recovery_a` for slot `_a`). **Do not use `fastboot boot`.**

## Verification

- QEMU aarch64 with the real FirstKernel 6.18.68 kernel: boots to second stage and starts `recovery` with both the current and fixed `modules.load.recovery` lists.
- Ramdisk/ZIP audit: 0 `.ko`, correct touch firmware, credits and `IseaMan` maintainer present, signed ZIP, installer restricted to `sapphire`/`sapphiren`.
- Flashed to `recovery_b` on a real sapphire device (Android 16 booted normally afterwards); full recovery hardware validation was done on the module-less base build `b760282e…`.

## Links

- Documentation: [README.md](README.md) (English) · [README_ES.md](README_ES.md) (Spanish)
- Technical notes: [FIRSTKERNEL-6.18-PORT.md](FIRSTKERNEL-6.18-PORT.md)
- Credits and license: [CREDITS.md](CREDITS.md)
