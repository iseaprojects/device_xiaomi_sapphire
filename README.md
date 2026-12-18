# OrangeFox Recovery R12.0 — Redmi Note 13 4G (`sapphire` / `sapphiren`)

**Unofficial** OrangeFox recovery (base R12.1, internal release R12.0) for the
Xiaomi Redmi Note 13 4G, codenames **sapphire** and **sapphiren** (SM6225-AD).
Built as the **Sapphire Community Edition** from the dedicated
`device/xiaomi/sapphire` device tree.

> **Supported devices:** `sapphire` and `sapphiren` only.
> Do not flash on `topaz`, `tapas`, `creek` or other models.

**Docs:** [Installation](INSTALL.md) · [Technical notes & building](TECHNICAL.md) ·
[Technical history (ES)](FIRSTKERNEL-6.18-PORT.md) · [Credits](CREDITS.md) ·
[Releases](https://github.com/iseaprojects/device_xiaomi_sapphire/releases)  
**Español:** [README_ES.md](README_ES.md) · [INSTALACIÓN](INSTALL_ES.md)

---

## Current release

[`fox-12.0-sapphire-20261217`](https://github.com/iseaprojects/device_xiaomi_sapphire/releases/tag/fox-12.0-sapphire-20261217)

| File | Size | SHA-256 |
|---|---:|---|
| `OrangeFox-R12.0-Unofficial-sapphire.zip` | 62 986 275 bytes | `2ab5946ff985a521f230014b5d909c2882fadbc26ab4fa89f57b565b7d8e03b8` |
| `recovery-sapphire.img` | 104 857 600 bytes | `44428dc778bc61ca86ea5b47b2aa5a454d4dea2b5f1528719a45ba54993336e7` |

- `OrangeFox-R12.0-Unofficial-sapphire.zip` — signed installer for flashing from
  an existing recovery. Native target: `sapphire`, with `sapphiren` as accepted
  alias.
- `recovery-sapphire.img` — ramdisk-only image for the active slot's `recovery`
  partition. It does not include a kernel.

## Features

- **Module-less:** ships no `.ko` files and uses the `vendor_boot` and
  `vendor_dlkm` modules already installed on the phone, from the same kernel as
  `boot`.
- **Compatible out of the box** with FirstKernel 6.18.x and stock 5.15 kernels
  (with matching kernel stacks).
- **Data-friendly:** FBE/`metadata` decryption and F2FS `/data` encryption are
  supported; no wipe or format is needed.
- **Full A/B support** with `vendor_boot`, `init_boot`, `dtbo` and `vendor_dlkm`.
- **Standard recovery tooling:** ADB, MTP, sideload, USB OTG, microSD, fastbootd,
  backup/restore, ZIP and image flashing, OrangeFox app manager and addons.
- **Sapphire hardware:** `focaltech_ts_i2c` touch (firmware v0x2f), QG
  battery/charging profile with battery authentication, AIDL vibrator HAL and
  flashlight.
- **Community touches:** credits inside recovery (**Settings → About → Credits**),
  maintainer **IseaMan** in About and `CREDITS.txt` at the root of the ZIP.

## Compatibility

| Kernel / ROM in `boot` + `vendor_boot` | Status |
|---|---|
| FirstKernel 6.18.x (`Angelpro09xd/FirstKernel-4-Sapphire`), including 6.18.68 | Works out of the box |
| FirstKernel 6.18.x with the stage1 touch-fix patch | Works |
| Stock 5.15 kernel (HyperOS, Lunaris 3.14 or stock-based ROMs) | Compatible; community reports welcome |
| Other custom 6.18 kernels | Usually works if FirstKernel-derived; otherwise regenerate the manifest |
| Mismatched kernel stacks (`boot`, `vendor_boot`, `vendor_dlkm` from different builds) | **Not compatible** |

See [TECHNICAL.md](TECHNICAL.md#compatibility) for details.

## Installation at a glance

1. Back up your current recovery first and do not wipe `/data`.
2. **From an existing OrangeFox/TWRP:** flash
   `OrangeFox-R12.0-Unofficial-sapphire.zip` with no wipes, then reboot to
   recovery.
3. **From fastboot:** flash `recovery-sapphire.img` to the active slot's recovery
   partition, e.g. `fastboot flash recovery_b recovery-sapphire.img` (use
   `recovery_a` for slot `_a`). **Do not use `fastboot boot`.**

Full steps, restoring the previous recovery and troubleshooting:
[INSTALL.md](INSTALL.md) (English) · [INSTALL_ES.md](INSTALL_ES.md) (Español).

## Project status

- **Type:** community, unofficial build signed with the tree's test keys.
- **Device tree:** `device/xiaomi/sapphire` — product `twrp_sapphire`, target
  `twrp_sapphire-eng`, branch `sapphire`.
- **Validation:** built with `lunch twrp_sapphire-eng`; tested in QEMU aarch64
  with the real FirstKernel 6.18.68 kernel (current and fixed
  `modules.load.recovery` lists); audited as ramdisk/ZIP (0 `.ko`, touch
  firmware, credits, signed installer); flashed to `recovery_b` on a real
  sapphire device, where Android 16 booted normally afterwards. Full hardware
  recovery testing was done on the module-less base build `b760282e…`, which
  shares the same recovery/module logic. Details:
  [RELEASE-NOTES.md](RELEASE-NOTES.md).

## Credits

Full list in [CREDITS.md](CREDITS.md).

- **IseaMan (`iseaprojects`)** — sapphire port, dedicated device tree,
  module-less recovery integration, 6.18 manifest, testing, documentation,
  builds and maintenance.
- **AI agents** — **Claude (Anthropic)** for the module-less community design
  review; **OpenCode AI agents** for engineering assistance, 6.18 bootloop
  debugging, QEMU validation, manifest generation and documentation.
- **Angel (`Angelpro09xd`)** — [FirstKernel-4-Sapphire](https://github.com/Angelpro09xd/FirstKernel-4-Sapphire),
  sapphire 6.18 kernel, AnyKernel3 ZIP and technical help during the port.
- **OrangeFox Recovery Project** and **TeamWin Recovery Project (TWRP)** —
  recovery, UI, installer, technical base and contributors.
- **Darth9 / OrangeFox topaz tree** and **chickendrop89** — original
  `orangefox_device_xiaomi_tapas` tree.
- **Lunaris 3.14**, **Allenbv** and the sapphire community — reference stock
  ROM, support and testing contributions.

The device tree and scripts in this repository are distributed under
**GPL-3.0-or-later** (see [LICENSE](LICENSE)), consistent with OrangeFox.
Proprietary Xiaomi/third-party blobs retain their original licenses. FirstKernel
is GPL-2.0; if you redistribute a patched ZIP, link to the corresponding kernel
source.

Repository: [iseaprojects/device_xiaomi_sapphire](https://github.com/iseaprojects/device_xiaomi_sapphire)
