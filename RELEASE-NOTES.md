# OrangeFox R12.0 Unofficial for Redmi Note 13 4G (`sapphire` / `sapphiren`)

Sapphire Community Edition — a community-built OrangeFox recovery for the Xiaomi
Redmi Note 13 4G. It uses a dedicated sapphire/sapphiren device tree and runs
with the kernel modules already installed on your phone.

**Supported only:** `sapphire` and `sapphiren`. Do not flash on other models.

## Downloads

| File | Size | SHA-256 |
|---|---:|---|
| `OrangeFox-R12.0-Unofficial-sapphire.zip` | 62 986 275 bytes | `2ab5946ff985a521f230014b5d909c2882fadbc26ab4fa89f57b565b7d8e03b8` |
| `recovery-sapphire.img` | 104 857 600 bytes | `44428dc778bc61ca86ea5b47b2aa5a454d4dea2b5f1528719a45ba54993336e7` |

The ZIP installs from an existing OrangeFox/TWRP recovery. The image is for the
active slot's `recovery` partition and does not include a kernel.

## Installation

1. Back up your current recovery first. No wipes are needed, and `/data` is left
   untouched.
2. From OrangeFox/TWRP: flash `OrangeFox-R12.0-Unofficial-sapphire.zip` and reboot
   to recovery.
3. From fastboot: flash `recovery-sapphire.img` to your active slot, for example
   `fastboot flash recovery_b recovery-sapphire.img` (use `recovery_a` for slot
   A). Do not use `fastboot boot`.

Full instructions, troubleshooting and technical details are in the
[repository](https://github.com/iseaprojects/device_xiaomi_sapphire).
