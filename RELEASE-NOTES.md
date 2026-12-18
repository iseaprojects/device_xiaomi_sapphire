# Release — OrangeFox R12.0 Unofficial · sapphire (Sapphire Community Edition, device tree full sapphire, módulos sin `.ko`)

**Fecha:** 2026-12-17
**Edición:** Sapphire Community Edition (solo `sapphire` / `sapphiren`)
**Dispositivo:** Xiaomi Redmi Note 13 4G (`sapphire` / `sapphiren`, SM6225-AD)
**Device tree:** `device/xiaomi/sapphire` (producto `twrp_sapphire`, target
`twrp_sapphire-eng`)
**Base:** OrangeFox `fox_12.1` (árbol base OrangeFox `device/topaz` `b2bb6d1`)
**Rama:** `sapphire`

## Artefactos

| Archivo | Tamaño | SHA-256 |
|---|---:|---|
| `OrangeFox-R12.0-Unofficial-sapphire.zip` | 62986275 bytes | `2ab5946ff985a521f230014b5d909c2882fadbc26ab4fa89f57b565b7d8e03b8` |
| `recovery-sapphire.img` | 104857600 bytes | `44428dc778bc61ca86ea5b47b2aa5a454d4dea2b5f1528719a45ba54993336e7` |

El ZIP está firmado con las claves de test del árbol OrangeFox (`META-INF/CERT.*`)
y contiene el mismo `recovery.img` (SHA-256 `44428dc7…36e7`). Incluye
`CREDITS.txt` en la raíz y su instalador nativo está configurado para
`TARGET_DEVICE="sapphire"` / `TARGET_DEVICE_ALT="sapphiren"`. El `.img` es un
ramdisk para la partición `recovery` de la ranura activa; **no incluye kernel**.

Firmware táctil incluido en el ramdisk:
`vendor/firmware/focaltech_ts_fw_samsung_ft3519t.bin`
(69008 bytes, SHA-256 `71d109a91da619c94229d06e833e81f93e23851e7b7fdd851815d357d956f2eb`,
versión `0x2f`).

## Cambios principales

- **Sin `.ko` empaquetados:** eliminados los 379 módulos de
  `prebuilt/vendor/lib/modules/1.1/` y los 2 módulos de
  `prebuilt/vendor_boot/ramdisk/lib/modules/`.
- **Manifiesto de primera etapa solo-texto** en `/lib/modules/6.18/`
  (`prebuilt/stage1-manifest-6.18/`): 204 entradas, `modules.dep` con rutas
  absolutas `/lib/modules/<archivo>.ko` hacia los módulos del `vendor_boot`
  instalado; excluye `xiaomi_touch.ko` y `focaltech_fts_i2c.ko` para evitar el
  choque de símbolos/CRCs de FirstKernel 6.18.
- **TWRP carga módulos de hardware desde `vendor_dlkm`** vía
  `TW_LOAD_VENDOR_MODULES`, incluidos los 5 módulos de autenticación de batería
  (`battery_auth_class`, `auth_battery`, `ds28e30_verify`, `slg_verify`,
  `stick_verify`) y el stack táctil de sapphire (`focaltech_ts_i2c`, `lct_tp`,
  `xiaomi_touch_game`, `panel_event_notifier`, `miev`).
- **Firmware táctil sapphire v0x2f** en lugar del firmware de topaz.
- **Device tree full sapphire/sapphiren:** el árbol ahora vive en
  `device/xiaomi/sapphire` con producto `twrp_sapphire`
  (`twrp_sapphire.mk`, `fox_sapphire.mk`), `AndroidProducts.mk` con
  `twrp_sapphire-user/userdebug/eng`, `vendorsetup.sh` con `FDEVICE="sapphire"`
  y `TARGET_DEVICE_ALT="sapphiren"`,
  `TARGET_OTA_ASSERT_DEVICE := sapphire,sapphiren`, `board-info.txt` con
  `require board=sapphire|sapphiren`, `Android.mk` y
  `recovery/root/system/bin/unified-script.sh` limitados a sapphire/sapphiren,
  librerías internas `libgptutils*.sapphire` y `ro.display.series=Redmi Note 13
  4G` en `system.prop`. El build sale como
  `OrangeFox-R12.0-Unofficial-sapphire.zip` y el instalador ya lleva
  `TARGET_DEVICE="sapphire"` / `TARGET_DEVICE_ALT="sapphiren"` de forma nativa.
- **Branding y créditos de sapphire:** mantenedor **IseaMan** en «Acerca de»
  (`OF_MAINTAINER := IseaMan` en `device.mk`), créditos comunitarios en
  `/twres/credits.txt` (IseaMan, agentes de IA, Angel, base OrangeFox/TWRP y
  comunidad) y `CREDITS.txt` en la raíz del ZIP. Se aplica con
  `tools/orangefox_sapphire_branding.sh` (callback `--first-call`/`--last-call`
  vía `vendorsetup.sh`) y `prebuilt/credits.txt`.
- **Herramientas para la comunidad:**
  - `tools/gen_stage1_manifest.py` — regenera el manifiesto 6.18 desde metadatos
    de `vendor_boot` sin copiar `.ko`.
  - `kernel-patches/firstkernel-6.18-stage1-touch-fix.patch` — parche upstream
    para el repo de FirstKernel.
  - `tools/patch_firstkernel_ak3.py` — parche opcional de un ZIP AnyKernel3 de
    FirstKernel ya descargado.
- Documentación en inglés (`README.md`, por defecto) y en español
  (`README_ES.md`, `FIRSTKERNEL-6.18-PORT.md`), más créditos completos en
  `CREDITS.md`.

## Verificación

- **QEMU aarch64 con kernel real FirstKernel 6.18.68 (`Image`) y la build final
  `44428dc7…36e7` (target `twrp_sapphire-eng`):**
  - `vendor_boot` actual con `modules.load.recovery` defectuoso (incluye
    `xiaomi_touch.ko` + `focaltech_fts_i2c.ko`): sin errores de módulos ni
    `exports duplicate`, llega a segunda etapa e inicia `recovery`.
  - Lista `stage1` corregida: mismo resultado.
- **Imagen desempaquetada/auditada:** 0 archivos `.ko` en el ramdisk; sin
  `/vendor/lib/modules` ni `/vendor_boot`; manifiesto 6.18 con 4 archivos de
  texto; firmware táctil presente con hash correcto; `/twres/credits.txt`
  (1205 bytes) idéntico a `prebuilt/credits.txt`; `IseaMan` compilado en
  `DataManager::SetDefaultValues` del binario `recovery`; ZIP con `CREDITS.txt`
  (1205 bytes), firmas `META-INF/CERT.RSA`/`CERT.SF`/`MANIFEST.MF` e instalador
  nativo `TARGET_DEVICE="sapphire"` / `TARGET_DEVICE_ALT="sapphiren"`; el ZIP
  se genera como `OrangeFox-R12.0-Unofficial-sapphire.zip` y los props del
  recovery salen con `ro.product.device=sapphire`, `ro.product.name=fox_sapphire`
  y `ro.product.model=Redmi Note 13 4G`.
- **Estado en teléfono real:** esta build del device tree full sapphire se
  flasheó en `recovery_b` (solo `fastboot flash recovery_b`, sin tocar otras
  particiones) y Android 16 arrancó normal (`sys.boot_completed=1`); la prueba
  completa de recovery en hardware corresponde a la base sin `.ko` `b760282e…`
  (ver abajo).
- **Kernel stock 5.15:** se verificó que `init` ignora `/lib/modules/6.18` y usa
  el `/lib/modules` plano del `vendor_boot` stock (la prueba completa en QEMU no
  alcanza la segunda etapa por módulos de hardware real del kernel stock, no por
  el recovery).
- **Teléfono real (sapphire, Android 16 / Lunaris 3.14, FirstKernel 6.18.68,
  ranura `_b`):** prueba realizada sobre la build sin `.ko` `b760282e…33d2`
  (misma arquitectura de recovery/módulos); las builds posteriores de
  créditos/branding y del device tree full sapphire conservan esa lógica y se
  validaron en QEMU y auditoría de artefactos. Recovery flasheado solo en
  `recovery_b` (sin tocar `boot`, `vendor_boot`, `vendor_dlkm`, `dtbo`, `vbmeta`
  ni `/data`) y probado:
  - Arrancó hasta la UI de OrangeFox con **224 módulos** cargados: 204 de primera
    etapa mediante el manifiesto `/lib/modules/6.18/` (desde los `.ko` reales del
    `vendor_boot`) + 20 módulos de hardware cargados por TWRP desde
    `vendor`/`vendor_dlkm` (`focaltech_ts_i2c`, `lct_tp`, `xiaomi_touch_game`,
    `auth_battery`, `battery_auth_class`, `ds28e30_verify`, `slg_verify`,
    `stick_verify`, `xm_smart_chg`, etc.).
  - Sin errores de módulos (`Failed to insmod`, `disagrees`, `Unresolved`,
    `exports duplicate`) en `/tmp/recovery.log`.
  - Batería: capacidad `100`, estado `Charging`, temperatura `26.3 °C`; QG
    inicializó `qbg-battery-profile-guanyu-5000mAh-new` y `auth_battery` /
    `battery_auth_class` quedaron cargados.
  - Táctil: `focaltech_ts_i2c` en uso, nodo de entrada `fts_ts` presente,
    `/proc/tp_info` → `[Vendor]samsung,[FW]0x2f,[IC]ft3519t` (firmware v0x2f del
    ramdisk coincide con el chip).
  - `/metadata` y `/cache` montados; `/data` descifrado y montado en
    `/dev/block/dm-14` (la UI muestra la pantalla de patrón habitual).
  - ADB root funcional en recovery (`adb shell`), proceso `recovery` y HAL de
    vibrador activos.
  - Al reiniciar, Android 16 (Lunaris 3.14) arrancó normalmente con
    FirstKernel `6.18.68-FirstKernel` y `sys.boot_completed=1`.
- **Build previa con módulos (`0dd95a7d…`)** también validada en dispositivo con
  descifrado por patrón, backup/restore de `/cache`, MTP, ADB, flash de ZIP y
  táctil.

## Instalación

1. Respalda tu recovery actual (y las particiones de arranque si es tu primera
   vez). No formatees `/data`.
2. Desde OrangeFox/TWRP existente: flashea
   `OrangeFox-R12.0-Unofficial-sapphire-community.zip` sin wipes y reinicia a
   recovery. El instalador solo acepta `sapphire` o `sapphiren`.
3. Desde bootloader: `fastboot flash recovery_b recovery-sapphire-community.img`
   (o `recovery_a` si la ranura activa es `_a`). **No uses `fastboot boot`.**

## Limitaciones conocidas

- Build no oficial firmada con claves de test; solo para `sapphire`/`sapphiren`.
- El manifiesto 6.18 está atado a los nombres de módulos de FirstKernel 6.18;
  si un kernel 6.18 distinto cambia el conjunto, regenera el manifiesto.
- No mezcles kernels/módulos de builds distintas (`boot`, `vendor_boot`,
  `vendor_dlkm` deben coincidir).
- El proyecto no modifica la ROM ni rootifica el sistema; los addons incluidos
  son los de OrangeFox.

## Créditos

Lista completa en `CREDITS.md`.

- **IseaMan (`iseaprojects`)** — port a sapphire, integración del recovery sin
  `.ko`, manifiesto 6.18, pruebas, documentación, builds y mantenimiento.
- **Agentes de IA** — Claude (Anthropic) por la revisión del diseño comunitario
  sin módulos; agentes de IA de OpenCode por ingeniería, depuración, QEMU,
  manifiesto y documentación.
- **Angel (`Angelpro09xd`)** — FirstKernel-4-Sapphire 6.18 y ayuda técnica.
- **OrangeFox Recovery Project**, **TeamWin (TWRP)**, árbol base `topaz`,
  **chickendrop89** (`tapas`), **Lunaris 3.14**, **Allenbv** y la comunidad
  sapphire.
