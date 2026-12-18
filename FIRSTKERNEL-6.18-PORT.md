# Port comunitario de OrangeFox para sapphire / FirstKernel 6.18

Device tree: `device/xiaomi/sapphire` (rama `sapphire`, target
`twrp_sapphire-eng`), derivado del árbol comunitario previo basado en
`OrangeFox/device/topaz` `fox_12.1` (commit `b2bb6d1`). Documento técnico de la
versión comunitaria sin módulos `.ko` empaquetados.

## Build de FirstKernel usado como referencia

| Dato | Valor |
|---|---|
| ZIP AnyKernel3 | `FirstKernel-6.18.68-SukiSU-Ultra-sapphire-20261217.zip` |
| SHA-256 del ZIP | `8ae76f24068a0945708f8263ea7af80e7ef06bddec3d5bc0dd4ef01410d4eb5c` |
| Kernel release / vermagic | `6.18.68-FirstKernel` (`SMP preempt mod_unload modversions aarch64`) |
| `Image` SHA-256 | `85ef2414f2eb1b9b146021abae12d0a8037dd85d46651151a9f5a0e3b316c210` |
| `vendor_dlkm.img` SHA-256 | `7659e9c3d29e581617f14fba76496e2c2786bfe5e02d51a038ce14404d7c6fee` |
| `stage1_modules.tar.gz` SHA-256 | `6cf86ec06bf03da681a4af14b937cffa75a7ed743d7b62010089c748d2cfa98c` |
| Módulos | 379 en `vendor_dlkm` + 206 en `stage1` (los 206 de `stage1` son idénticos byte a byte a los de `vendor_dlkm`) |
| Repo kernel | https://github.com/Angelpro09xd/FirstKernel-4-Sapphire |

El `recovery.img` no lleva kernel (`BOARD_EXCLUDE_KERNEL_FROM_RECOVERY_IMAGE := true`);
el kernel lo aporta la partición `boot` y el ramdisk de modules lo aporta
`vendor_boot` (más `/vendor_dlkm` en segunda etapa).

## Arquitectura final: recovery sin `.ko`

El recovery es comunitario y agnóstico al build del kernel en la medida en que
los módulos instalados en el teléfono sean coherentes con el kernel de `boot`.
**No se empaqueta ningún `.ko`.**

1. **Primera etapa (`init` / `libmodprobe`).**
   - Android busca primero un directorio versionado `/lib/modules/<mayor>.<menor>`
     que coincida con el kernel en ejecución y, si no existe o no carga módulos,
     usa el directorio plano `/lib/modules` que aporta `vendor_boot`.
   - Para kernels **6.18** el ramdisk incluye `/lib/modules/6.18/` generado desde
     `prebuilt/stage1-manifest-6.18/` (solo texto: `modules.load.recovery`,
     `modules.dep`, `modules.softdep`, `modules.blocklist`; **0 `.ko`**).
     `modules.dep` usa rutas absolutas (`/lib/modules/foo.ko: …`) para que
     `libmodprobe` cargue los archivos regulares reales del `/lib/modules` plano
     del `vendor_boot` instalado (`Insmod` usa `O_NOFOLLOW`; los `.ko` del
     `vendor_boot` son archivos regulares, no symlinks).
   - La lista de carga (204 entradas) elimina `xiaomi_touch.ko` y
     `focaltech_fts_i2c.ko`, y conserva `xiaomi_touch_game.ko`, que es el que usa
     el driver táctil real de sapphire (`focaltech_ts_i2c.ko`).
   - Para kernels **stock 5.15** el directorio `6.18` no coincide con la versión
     mayor.menor del kernel y `init` usa directamente `/lib/modules` plano del
     `vendor_boot` stock.
   - El manifiesto se puede regenerar con
     `tools/gen_stage1_manifest.py <dir con metadatos stage1> prebuilt/stage1-manifest-6.18`.
2. **Segunda etapa (TWRP, `KernelModuleLoader`).**
   - `TW_LOAD_VENDOR_MODULES` en `device.mk` carga desde `/vendor_dlkm` (previa
     copia a tmpfs y bind-mount temporal) los módulos de hardware de sapphire:

     ```make
     TW_LOAD_VENDOR_MODULES += "battery_auth_class.ko auth_battery.ko ds28e30_verify.ko slg_verify.ko stick_verify.ko adsp_loader_dlkm.ko focaltech_ts_i2c.ko lct_tp.ko xiaomi_touch_game.ko qpnp-smb5-main.ko qcom-qpnp-qg.ko xm_smart_chg.ko usbpd.ko dwc3-msm.ko camera.ko msm_drm.ko msm_kgsl.ko panel_event_notifier.ko miev.ko spi-msm-geni.ko fs1815_dlkm.ko aw87xxx_dlkm.ko stm_nfc_i2c.ko"
     ```
   - `TW_LOAD_VENDOR_MODULES_EXCLUDE_GKI := true` y
     `TW_LOAD_VENDOR_BOOT_MODULES := true` se conservan.
3. **Firmware y usuarios.**
   - `prebuilt/vendor/firmware/focaltech_ts_fw_samsung_ft3519t.bin`: firmware
     táctil de sapphire v0x2f (69008 bytes, SHA-256
     `71d109a91da619c94229d06e833e81f93e23851e7b7fdd851815d357d956f2eb`), extraído
     de `/odm/firmware/` de Lunaris 3.14.
   - `prebuilt/vendor/` conserva los blobs de usuarios (vibrador, HALs, firmwares
     ODM, etc.). Se eliminaron `prebuilt/vendor/lib/modules/1.1/` (379 `.ko` y
     metadatos) y `prebuilt/vendor_boot/ramdisk/lib/modules/` (2 `.ko` sueltos).
   - `prebuilt/Android.mk` borra `/lib/modules`, `/vendor/lib/modules` y
     `/vendor_boot` del root de recovery, crea `/lib/modules/6.18/` con el
     manifiesto y copia `prebuilt/vendor`.
4. **Sin cambios en** `BoardConfig.mk`, `fox_sapphire.mk`, `recovery.fstab`,
   `twrp.flags` ni DTB/DTBO (`system.prop` solo actualiza `ro.display.series` a
   `Redmi Note 13 4G`).

## Device tree full sapphire (sapphire / sapphiren)

El árbol es `device/xiaomi/sapphire` con producto `twrp_sapphire` y target
`twrp_sapphire-eng`; `sapphire` y `sapphiren` son el mismo hardware (Redmi Note
13 4G) en variante con/sin NFC, por lo que el árbol acepta ambos codenames:

- `twrp_topaz.mk` → `twrp_sapphire.mk` (`PRODUCT_RELEASE_NAME := sapphire`,
  `PRODUCT_NAME := twrp_sapphire`, `PRODUCT_MODEL := Redmi Note 13 4G`) y
  `fox_topaz.mk` → `fox_sapphire.mk` (mismos ajustes de UI/pantalla).
- `AndroidProducts.mk`: `PRODUCT_MAKEFILES := $(LOCAL_DIR)/twrp_sapphire.mk` y
  `COMMON_LUNCH_CHOICES` con `twrp_sapphire-user/userdebug/eng`.
- `vendorsetup.sh`: `FDEVICE="sapphire"`, `TARGET_DEVICE_ALT="sapphiren"` y
  `FOX_LOCAL_CALLBACK_SCRIPT` apuntando al callback del nuevo árbol.
- `device.mk`: `TARGET_OTA_ASSERT_DEVICE := sapphire,sapphiren` y
  `OF_MAINTAINER := IseaMan`.
- `board-info.txt`: `require board=sapphire|sapphiren`.
- `Android.mk`: `ifeq ($(TARGET_DEVICE),sapphire)`;
  `gpt-utils/Android.bp` y `bootctrl/Android.bp`: `libgptutils.sapphire`,
  `libgptutils-sg.sapphire`, `libgptutils-bsg.sapphire`.
- `recovery/root/system/bin/unified-script.sh`: solo `sapphire` (23129RAA4G) y
  `sapphiren` (23124RA7EO), ambos descritos como Xiaomi Redmi Note 13 4G, con
  fallback a `sapphire`.
- `system.prop`: `ro.display.series=Redmi Note 13 4G`.
- `BoardConfig.mk`, `recovery.fstab`, `twrp.flags` y los blobs de
  `prebuilt/` se mantienen sin cambios.

Con `TARGET_PRODUCT=twrp_sapphire`, OrangeFox deriva `FOX_DEVICE=sapphire` y el
ZIP nativo es `OrangeFox-R12.0-Unofficial-sapphire.zip`, con
`TARGET_DEVICE="sapphire"` y `TARGET_DEVICE_ALT="sapphiren"` (ya no hace falta
parchear el instalador en el callback).


## Bootloop de recovery en FirstKernel 6.18 y solución sin tocar el kernel

Síntoma (histórico): cualquier ramdisk de recovery en FirstKernel 6.18 quedaba en
bucle en el logo Redmi sin ADB ni registros en pstore.

Causa (reproducida en QEMU aarch64 con el `Image` de FirstKernel, consola serie y
el initramfs real recovery + vendor_boot): el `modules.load.recovery` de `stage1`
de FirstKernel (206 entradas) incluye a la vez `xiaomi_touch.ko` y
`xiaomi_touch_game.ko`, dos drivers que exportan los mismos nombres
(`get_xiaomi_touch_class`, `xiaomitouch_register_modedata`) con **CRCs de
modversions distintos**:

- `focaltech_fts_i2c.ko` (en `stage1`) está compilado contra los símbolos de
  `xiaomi_touch.ko` (`get_xiaomi_touch_class` CRC `0xbcd57822`,
  `xiaomitouch_register_modedata` CRC `0xef902d60`).
- `focaltech_ts_i2c.ko` (driver táctil real de sapphire; en `vendor_dlkm` y en
  `TW_LOAD_VENDOR_MODULES`) está compilado contra los símbolos de
  `xiaomi_touch_game.ko` (`get_xiaomi_touch_class` CRC `0xaae236dd`,
  `xiaomitouch_register_modedata` CRC `0x6c018d35`).

Al cargar ambos en primera etapa, el kernel 6.18 rechaza `xiaomi_touch_game.ko`
en `verify_exported_symbols()` (`kernel/module/main.c`) con
`xiaomi_touch_game: exports duplicate symbol get_xiaomi_touch_class (owned by xiaomi_touch)`.
Como el init de primera etapa de recovery carga `modules.load.recovery` en modo
estricto (`LoadListedModules(strict=true)`), hace
`LOG(FATAL) "Failed to load kernel modules"` y `reboot("bootloader")` → bucle en
el logo. Si se quita solo `xiaomi_touch.ko` dejando `focaltech_fts_i2c.ko`, falla
este último por `disagrees about version of symbol get_xiaomi_touch_class`.

Solución comunitaria:

- El manifiesto `/lib/modules/6.18/` (solo metadatos) toma prioridad sobre la
  lista rota de `vendor_boot` en kernels 6.18 y carga los 204 módulos restantes
  desde los `.ko` reales del `vendor_boot` instalado, con `modules.dep`
  reescrito a rutas absolutas. No se modifica `vendor_boot` ni el kernel.
- `modules.blocklist` incluye `xiaomi_touch` y `focaltech_fts_i2c` como defensa
  adicional.
- Parche opcional para el repo de FirstKernel:
  `kernel-patches/firstkernel-6.18-stage1-touch-fix.patch` (elimina las dos
  líneas conflictivas de `kernel_platform/ci/assets/stage1_modules.load.recovery`).
  También se incluye `tools/patch_firstkernel_ak3.py` para corregir un ZIP
  AnyKernel3 ya descargado; no es necesario para que el recovery funcione.

En QEMU con el kernel FirstKernel 6.18.68 y el initramfs de este recovery:

- Con el `vendor_boot` actual (lista rota con `xiaomi_touch.ko` incluido): la
  primera etapa carga los módulos desde `/lib/modules/*.ko` vía manifiesto,
  arranca la segunda etapa, lanza `recovery` y no hay `disagrees`, `exports
  duplicate`, `Unresolved` ni `Failed to load kernel modules`.
- Con la lista `stage1` corregida (sin `xiaomi_touch.ko` ni
  `focaltech_fts_i2c.ko`): mismo resultado.
- Con kernel stock 5.15 y módulos stock: se verificó que `init` ignora el
  directorio `6.18` y usa el `/lib/modules` plano del `vendor_boot` stock (la
  prueba completa en QEMU no llega a segunda etapa por módulos de hardware real
  del kernel stock, no por el recovery).

Validación en el teléfono real (sapphire, Android 16 / Lunaris 3.14,
FirstKernel `6.18.68-FirstKernel`, ranura `_b`): se flasheó únicamente
`recovery_b` con `recovery.img` de la build sin `.ko` `b760282e…33d2` y arrancó
recovery con 224 módulos (204 de primera etapa + 20 de TWRP), sin errores de
módulos; táctil `focaltech_ts_i2c` + `fts_ts` con `/proc/tp_info` en `0x2f`;
batería `100% Charging` a `26.3 °C` con perfil QG cargado; `/metadata` y
`/cache` montados; `/data` descifrado y montado en `dm-14`; ADB root funcional;
y Android arrancó normalmente al salir del recovery. La build final Sapphire
Community Edition (`12369609…955a`) conserva esa misma lógica y añade solo
créditos/branding; se validó en QEMU (lista `stage1` rota y corregida) y en la
auditoría de ramdisk/ZIP.

## Branding, créditos y edición Sapphire Community

Esta rama se distribuye como **Sapphire Community Edition** para `sapphire` /
`sapphiren` con el device tree full sapphire (`device/xiaomi/sapphire`, producto
`twrp_sapphire`, target `twrp_sapphire-eng`). La release se publica como
`OrangeFox-R12.0-Unofficial-sapphire.zip` y `recovery-sapphire.img`.

- **Mantenedor:** `OF_MAINTAINER := IseaMan` en `device.mk` (se compila en
  `DataManager::SetDefaultValues` y aparece en «Acerca de»).
- **Créditos en el recovery:** `prebuilt/credits.txt` se instala en
  `/twres/credits.txt` (pantalla **Ajustes → Acerca de → Créditos**) mediante el
  callback `tools/orangefox_sapphire_branding.sh --first-call`, registrado con
  `FOX_LOCAL_CALLBACK_SCRIPT` en `vendorsetup.sh`; `prebuilt/Android.mk` incluye
  además una copia de respaldo si `/twres` ya existe.
- **Créditos e instalador en el ZIP:** el callback `--last-call` (justo antes de
  firmar el ZIP) añade `CREDITS.txt` a la raíz. El instalador ya es nativo de
  sapphire: `FOX_DEVICE=sapphire` produce `TARGET_DEVICE="sapphire"` y
  `vendorsetup.sh` exporta `TARGET_DEVICE_ALT="sapphiren"`.
- **Créditos completos en el repo:** `CREDITS.md` (IseaMan, agentes de IA,
  Angel/Angelpro09xd por FirstKernel 6.18 y ayuda técnica, OrangeFox/TWRP, base
  topaz/tapas, Lunaris 3.14, Allenbv y comunidad sapphire).

## Reporte de batería en recovery

Síntoma original (build con módulos empaquetados): `qcom-qpnp-qg` no cargaba el
perfil de batería en recovery:

```
QG-K: qg_setup_battery: Failed to load battery-profile rc=-517
pm7250b_charger: smblib_get_prop_batt_capacity: Couldn't get capacity prop rc=-19
```

Causa: al final de `qg_load_battery_profile()`, `qcom-qpnp-qg.ko` obtiene el power
supply `batt_verify` con `power_supply_get_by_name("batt_verify")`. Si no existe
todavía devuelve `-EPROBE_DEFER` (`-517`). Ese power supply lo registra
`auth_battery.ko` (necesita `battery_auth_class.ko`; los proveedores son
`ds28e30_verify.ko`, `slg_verify.ko` y `stick_verify.ko`). Esos 5 módulos están
en `vendor_dlkm` de 6.18 pero NO están en el `stage1` de `vendor_boot` de
FirstKernel; en Android los carga `vendor_dlkm` en segunda etapa, por eso allí sí
funcionaba.

Solución actual: los 5 módulos de autenticación se añadieron a
`TW_LOAD_VENDOR_MODULES` para que TWRP los cargue desde `vendor_dlkm` en la
segunda etapa. En la build sin `.ko` probada en el teléfono, TWRP cargó 20
módulos desde `vendor`/`vendor_dlkm` (incluidos los 5 de autenticación y el stack
táctil); el reprobe de QG al registrarse `auth_battery` funcionó y el kernel
registró `qbg-battery-profile-guanyu-5000mAh-new`, `qg_batterydata_init: QG
Battery-profile loaded` y `qpnp_qg_probe: QG initialized! ... SOC=100`, con
`/sys/class/power_supply/battery/capacity` = `100`, estado `Charging` y
temperatura `26.3 °C`.

## Firmware táctil de sapphire

El árbol base de topaz traía
`prebuilt/vendor/firmware/focaltech_ts_fw_samsung_ft3519t.bin` del topaz
(53472 bytes, SHA-256 `46bc98ae…`, versión `0x36`). En sapphire el driver táctil
(`focaltech_ts_i2c.ko`, que depende de `lct_tp`, `xiaomi_touch_game`,
`panel_event_notifier` y `qpnp-smb5-main`; el genérico `focaltech_fts_i2c.ko`
está en la blocklist de `vendor_dlkm` de sapphire) actualiza el firmware del chip
cuando la versión del archivo no coincide con la del chip. El `.bin` de topaz
tiene otra escala de coordenadas y descalibraría el táctil.

Sustituido por el firmware de sapphire extraído de `/odm/firmware/` (Lunaris
3.14): 69008 bytes, SHA-256
`71d109a91da619c94229d06e833e81f93e23851e7b7fdd851815d357d956f2eb`, versión
`0x2f`, que coincide con la que reporta el chip en `0x2f`
(`/proc/tp_info` → `[Vendor]samsung,[FW]0x2f,[IC]ft3519t`).

## Recompilar

```bash
cd ~/ofox/fox_12.1
source build/envsetup.sh
lunch twrp_sapphire-eng
mka adbd recoveryimage
```

Si cambias el manifiesto o archivos de `prebuilt/`, borra antes
`out/target/product/sapphire/recovery/root/miui_prebuilt-timestamp`,
`out/target/product/sapphire/obj/FAKE/miui_prebuilt_intermediates/miui_prebuilt-timestamp`,
`ramdisk-recovery.*`, `recovery.img` y el ZIP.

Si el conjunto de módulos de `stage1` de FirstKernel cambia, regenera el
manifiesto:

```bash
python3 tools/gen_stage1_manifest.py /ruta/a/lib/modules prebuilt/stage1-manifest-6.18
```
