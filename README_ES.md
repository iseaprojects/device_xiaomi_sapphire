# OrangeFox Recovery R12.0 — Redmi Note 13 4G (`sapphire` / `sapphiren`)

Recovery **no oficial** de OrangeFox (base R12.1, versión interna R12.0) para el
Xiaomi Redmi Note 13 4G, codenames **sapphire** y **sapphiren** (SM6225-AD).
Compilado como **Sapphire Community Edition** con el device tree propio
`device/xiaomi/sapphire`.

> **Dispositivos soportados:** solo `sapphire` y `sapphiren`.
> No lo flashes en `topaz`, `tapas`, `creek` ni otros modelos.

**Docs:** [Instalación](INSTALL_ES.md) · [Instalación (EN)](INSTALL.md) ·
[Notas técnicas y compilación (EN)](TECHNICAL.md) · [Historial técnico (ES)](FIRSTKERNEL-6.18-PORT.md) ·
[Créditos](CREDITS.md) ·
[Releases](https://github.com/iseaprojects/device_xiaomi_sapphire/releases)  
**English:** [README.md](README.md)

---

## Release actual

[`fox-12.0-sapphire-20261217`](https://github.com/iseaprojects/device_xiaomi_sapphire/releases/tag/fox-12.0-sapphire-20261217)

| Archivo | Tamaño | SHA-256 |
|---|---:|---|
| `OrangeFox-R12.0-Unofficial-sapphire.zip` | 62 986 275 bytes | `2ab5946ff985a521f230014b5d909c2882fadbc26ab4fa89f57b565b7d8e03b8` |
| `recovery-sapphire.img` | 104 857 600 bytes | `44428dc778bc61ca86ea5b47b2aa5a454d4dea2b5f1528719a45ba54993336e7` |

- `OrangeFox-R12.0-Unofficial-sapphire.zip` — instalador firmado para flashear
  desde un recovery existente. Target nativo: `sapphire`, con `sapphiren` como
  alias aceptado.
- `recovery-sapphire.img` — imagen solo de ramdisk para la partición `recovery`
  de la ranura activa. No incluye kernel.

## Características

- **Sin módulos empaquetados:** no incluye archivos `.ko`; usa los módulos de
  `vendor_boot` y `vendor_dlkm` ya instalados en el teléfono, del mismo kernel
  que `boot`.
- **Compatible de fábrica** con FirstKernel 6.18.x y kernels stock 5.15 (con
  stacks de kernel que coincidan).
- **Respetuoso con los datos:** soporta descifrado FBE/`metadata` y `/data` F2FS
  con encriptación; no requiere wipes ni formateo.
- **Soporte A/B completo** con `vendor_boot`, `init_boot`, `dtbo` y
  `vendor_dlkm`.
- **Herramientas estándar de recovery:** ADB, MTP, sideload, OTG USB, microSD,
  fastbootd, backup/restore, flash de ZIP e imágenes, gestor de apps y addons de
  OrangeFox.
- **Hardware de sapphire:** táctil `focaltech_ts_i2c` (firmware v0x2f), perfil
  QG de batería/carga con autenticación de batería, vibrador vía HAL AIDL y
  linterna.
- **Detalles comunitarios:** créditos dentro del recovery (**Ajustes → Acerca de
  → Créditos**), mantenedor **IseaMan** en «Acerca de» y `CREDITS.txt` en la raíz
  del ZIP.

## Compatibilidad

| Kernel / ROM en `boot` + `vendor_boot` | Estado |
|---|---|
| FirstKernel 6.18.x (`Angelpro09xd/FirstKernel-4-Sapphire`), incluidas 6.18.68 | Funciona sin pasos extra |
| FirstKernel 6.18.x con el parche stage1 touch-fix | Funciona |
| Kernel stock 5.15 (HyperOS, Lunaris 3.14 o ROMs basadas en stock) | Compatible; se agradecen reportes |
| Otros kernels 6.18 personalizados | Suele funcionar si derivan de FirstKernel; si no, regenerar el manifiesto |
| Stacks de kernel mezclados (`boot`, `vendor_boot`, `vendor_dlkm` de builds distintas) | **No compatible** |

Detalle en [TECHNICAL.md](TECHNICAL.md#compatibility) (inglés).

## Instalación rápida

1. Respalda tu recovery actual y no borres `/data`.
2. **Desde OrangeFox/TWRP existente:** flashea
   `OrangeFox-R12.0-Unofficial-sapphire.zip` sin wipes y reinicia a recovery.
3. **Desde fastboot:** flashea `recovery-sapphire.img` en la partición `recovery`
   de la ranura activa, p. ej. `fastboot flash recovery_b recovery-sapphire.img`
   (usa `recovery_a` si la ranura es `_a`). **No uses `fastboot boot`.**

Pasos completos, cómo restaurar el recovery anterior y solución de problemas:
[INSTALL_ES.md](INSTALL_ES.md) · [INSTALL.md](INSTALL.md) (English).

## Estado del proyecto

- **Tipo:** build comunitaria no oficial, firmada con las claves de test del árbol.
- **Device tree:** `device/xiaomi/sapphire` — producto `twrp_sapphire`, target
  `twrp_sapphire-eng`, rama `sapphire`.
- **Validación:** compilada con `lunch twrp_sapphire-eng`; probada en QEMU
  aarch64 con el kernel real FirstKernel 6.18.68 (lista `modules.load.recovery`
  actual y corregida); auditada como ramdisk/ZIP (0 `.ko`, firmware táctil,
  créditos, instalador firmado); flasheada en `recovery_b` en un sapphire real,
  donde Android 16 arrancó normal después. La prueba completa de recovery en
  hardware se hizo sobre la build base sin `.ko` `b760282e…`, que comparte la
  misma lógica de recovery/módulos. Detalle:
  [RELEASE-NOTES.md](RELEASE-NOTES.md).

## Créditos

Lista completa en [CREDITS.md](CREDITS.md).

- **IseaMan (`iseaprojects`)** — port a sapphire, device tree propio,
  integración del recovery sin `.ko`, manifiesto 6.18, pruebas, documentación,
  builds y mantenimiento.
- **Agentes de IA** — **Claude (Anthropic)** por la revisión del diseño
  comunitario sin módulos; **agentes de IA de OpenCode** por ingeniería,
  depuración del bootloop 6.18, validación en QEMU, generación del manifiesto y
  documentación.
- **Angel (`Angelpro09xd`)** — [FirstKernel-4-Sapphire](https://github.com/Angelpro09xd/FirstKernel-4-Sapphire),
  kernel 6.18 para sapphire, ZIP AnyKernel3 y ayuda técnica durante el port.
- **OrangeFox Recovery Project** y **TeamWin Recovery Project (TWRP)** —
  recovery, interfaz, instalador, base técnica y colaboradores.
- **Darth9 / OrangeFox topaz tree** y **chickendrop89** — árbol original
  `orangefox_device_xiaomi_tapas`.
- **Lunaris 3.14**, **Allenbv** y la comunidad sapphire — ROM stock de
  referencia, aportes y pruebas.

El device tree y los scripts de este repositorio se distribuyen bajo
**GPL-3.0-or-later** (ver [LICENSE](LICENSE)), en línea con OrangeFox. Los blobs
propietarios de Xiaomi y terceros conservan sus licencias originales. FirstKernel
es GPL-2.0; si redistribuyes un ZIP parcheado, enlaza la fuente correspondiente
del kernel.

Repositorio: [iseaprojects/device_xiaomi_sapphire](https://github.com/iseaprojects/device_xiaomi_sapphire)
