# Port de módulos FirstKernel 6.18 para OrangeFox (sapphire / sapphiren)

Rama: `fox-12.1-fk618` (basada en `OrangeFox/device/topaz` `fox_12.1`, commit `b2bb6d1`).

## Build de FirstKernel usado

| Dato | Valor |
|---|---|
| ZIP AnyKernel3 | `FirstKernel-6.18.68-SukiSU-Ultra-sapphire-20261217.zip` |
| SHA-256 del ZIP | `8ae76f24068a0945708f8263ea7af80e7ef06bddec3d5bc0dd4ef01410d4eb5c` |
| Kernel release / vermagic | `6.18.68-FirstKernel` (`SMP preempt mod_unload modversions aarch64`) |
| `Image` SHA-256 | `85ef2414f2eb1b9b146021abae12d0a8037dd85d46651151a9f5a0e3b316c210` |
| `vendor_dlkm.img` SHA-256 | `7659e9c3d29e581617f14fba76496e2c2786bfe5e02d51a038ce14404d7c6fee` |
| `stage1_modules.tar.gz` SHA-256 | `6cf86ec06bf03da681a4af14b937cffa75a7ed743d7b62010089c748d2cfa98c` |
| Módulos | 379 en `vendor_dlkm` + 206 en `stage1` (los 206 de stage1 son idénticos byte a byte a los de `vendor_dlkm`) |

Todos los `.ko` del árbol (`prebuilt/vendor/lib/modules/1.1/` y
`prebuilt/vendor_boot/ramdisk/lib/modules/`) declaran `vermagic 6.18.68-FirstKernel`.
El `recovery.img` sigue sin kernel (`BOARD_EXCLUDE_KERNEL_FROM_RECOVERY_IMAGE := true`);
el kernel 6.18 lo aporta la partición `boot` (instalado con este mismo ZIP AnyKernel3).

## Cambios

- `prebuilt/vendor/lib/modules/1.1/`: sustituidos los 231 `.ko` de 5.15 por los 379 `.ko`
  de `vendor_dlkm.img` del build anterior. `modules.dep`, `modules.alias` y `modules.softdep`
  regenerados con `depmod -b ... 1.1` sobre esos 379 módulos; `modules.blocklist` y
  `system_dlkm.modules.blocklist` copiados de `vendor_dlkm`; `modules.load.recovery` copiado
  de `stage1` (206 entradas, todas presentes en el conjunto 6.18).
- `prebuilt/vendor_boot/ramdisk/lib/modules/`: `qcom-scm.ko` y `qcom_ipc_logging.ko`
  sustituidos por los de `stage1` 6.18.
- `device.mk`: `TW_LOAD_VENDOR_MODULES` actualizado a módulos reales de sapphire 6.18
  (se eliminaron los nombres de topaz/tapas `goodix_ts_9896.ko`, `xiaomi_tp.ko`,
  `nt36672s_spi.ko`, `td4376_spi.ko` y el inexistente en 6.18 `qti_battery_charger.ko`):

  ```make
  TW_LOAD_VENDOR_MODULES  += "adsp_loader_dlkm.ko focaltech_ts_i2c.ko lct_tp.ko xiaomi_touch_game.ko qpnp-smb5-main.ko qcom-qpnp-qg.ko xm_smart_chg.ko usbpd.ko dwc3-msm.ko camera.ko msm_drm.ko msm_kgsl.ko panel_event_notifier.ko miev.ko spi-msm-geni.ko fs1815_dlkm.ko aw87xxx_dlkm.ko stm_nfc_i2c.ko"
  ```

- No se tocó `BoardConfig.mk`, `recovery.fstab`, `twrp.flags`, `system.prop`, `fox_topaz.mk`
  ni DTB/DTBO.

## Arreglo del bootloop de recovery en FirstKernel 6.18

Síntoma: cualquier ramdisk de recovery (OrangeFox del port, OrangeFox oficial, recovery
stock con root) quedaba en bucle en el logo Redmi sin ADB ni registros en pstore.

Causa (reproducida en QEMU aarch64 con el `Image` de FirstKernel, consola serie y el
initramfs real recovery + vendor_boot): el `modules.load.recovery` de `stage1` de
FirstKernel (206 entradas) incluye a la vez `xiaomi_touch.ko` y `xiaomi_touch_game.ko`,
dos drivers que exportan los mismos nombres (`get_xiaomi_touch_class`,
`xiaomitouch_register_modedata`) pero con **CRCs de modversions distintos**:

- `focaltech_fts_i2c.ko` (en el listado de `stage1`) está compilado contra los símbolos de
  `xiaomi_touch.ko` (`get_xiaomi_touch_class` CRC `0xbcd57822`,
  `xiaomitouch_register_modedata` CRC `0xef902d60`).
- `focaltech_ts_i2c.ko` (el driver táctil real de sapphire; presente en `vendor_dlkm` y en
  `TW_LOAD_VENDOR_MODULES`) está compilado contra los símbolos de `xiaomi_touch_game.ko`
  (`get_xiaomi_touch_class` CRC `0xaae236dd`, `xiaomitouch_register_modedata` CRC
  `0x6c018d35`).

Al cargar ambos en primera etapa, `xiaomi_touch_game.ko` es rechazado por el kernel 6.18 en
`verify_exported_symbols()` (`kernel/module/main.c`) con
`xiaomi_touch_game: exports duplicate symbol get_xiaomi_touch_class (owned by xiaomi_touch)`.
Como el init de primera etapa de recovery carga `modules.load.recovery` en modo estricto
(`LoadListedModules(strict=true)`), hace `LOG(FATAL) "Failed to load kernel modules"` y
`reboot("bootloader")` → bucle en el logo sin rastro en pstore. Si se quita
`xiaomi_touch.ko` dejando `focaltech_fts_i2c.ko`, falla este último por
`disagrees about version of symbol get_xiaomi_touch_class` (CRC de `xiaomi_touch.ko`).

Arreglo (sin tocar la partición `vendor_boot`): el ramdisk de recovery incluye su propio
directorio `/lib/modules/6.18/`, que el init de primera etapa prioriza sobre el
`/lib/modules` plano de `vendor_boot` por coincidir con la versión mayor.menor del kernel:

- `prebuilt/vendor/lib/modules/1.1/modules.load.recovery`: eliminadas las líneas
  `xiaomi_touch.ko` y `focaltech_fts_i2c.ko` y añadidos los 5 módulos de autenticación de
  batería (209 entradas; se conserva `xiaomi_touch_game.ko`, que es el que usa sapphire
  junto con `focaltech_ts_i2c.ko` y `lct_tp.ko` que carga después OrangeFox vía
  `TW_LOAD_VENDOR_MODULES`).
- `prebuilt/Android.mk`: en `LOCAL_POST_INSTALL_CMD` crea `lib/modules/6.18/` en el root
  del recovery, copia ahí los 209 `.ko` listados desde `prebuilt/vendor/lib/modules/1.1/`
  (idénticos byte a byte a los de FirstKernel 6.18), copia `modules.load.recovery` y
  regenera la metadata con `$(DEPMOD) -b $(TARGET_RECOVERY_ROOT_OUT) 6.18` (así
  `modules.dep` ya no empareja `focaltech_fts_i2c.ko` con `xiaomi_touch_game.ko`).

En QEMU con este initramfs la primera etapa carga los 209 módulos sin errores, arranca la
segunda etapa de init y lanza el proceso `recovery`; no aparece ningún `disagrees`, 
`Unresolved` ni `exports duplicate`.

`prebuilt/vendor/lib/modules/1.1/` conserva los 379 `.ko` del build de FirstKernel y el
`vendor_boot` de la partición no se modifica.

## Arreglo del reporte de batería en recovery

Síntoma: `qcom-qpnp-qg` no cargaba el perfil de batería en recovery:
`QG-K: qg_setup_battery: Failed to load battery-profile rc=-517` y
`pm7250b_charger: smblib_get_prop_batt_capacity: Couldn't get capacity prop rc=-19`
(la capacidad de `/sys/class/power_supply/battery/capacity` salía vacía).

Causa: al final de `qg_load_battery_profile()`, `qcom-qpnp-qg.ko` obtiene el power supply
`batt_verify` con `power_supply_get_by_name("batt_verify")`. Si no existe todavía devuelve
`-EPROBE_DEFER` (`-517`). Ese power supply lo registra `auth_battery.ko` (necesita
`battery_auth_class.ko`; los proveedores de autenticación son `ds28e30_verify.ko`,
`slg_verify.ko` y `stick_verify.ko`). Esos 5 módulos están en `vendor_dlkm` 6.18 pero no
estaban en la lista de primera etapa `modules.load.recovery` (206 entradas); en Android los
carga después `vendor_dlkm` en segunda etapa, por eso allí sí funcionaba.

Arreglo: añadidos `battery_auth_class.ko`, `auth_battery.ko`, `ds28e30_verify.ko`,
`slg_verify.ko` y `stick_verify.ko` a `modules.load.recovery` justo antes de
`qpnp-smb5-main.ko` / `qcom-qpnp-qg.ko` (209 entradas en total; los `.ko` ya estaban en
`prebuilt/vendor/lib/modules/1.1/`). Verificado en caliente en el teléfono con el recovery
anterior: al cargar esos módulos, QG inicializó
`qbg-battery-profile-guanyu-5000mAh-new` y `battery` pasó a reportar capacidad y estado de
carga. En QEMU la primera etapa carga los 209 módulos sin errores de símbolos.

## Firmware táctil de sapphire

El device tree base de topaz traía `prebuilt/vendor/firmware/focaltech_ts_fw_samsung_ft3519t.bin`
del topaz (53472 bytes, SHA-256 `46bc98ae…`, versión `0x36`). En sapphire el driver táctil
(`focaltech_ts_i2c.ko`, que depende de `lct_tp`, `xiaomi_touch_game`, `panel_event_notifier`
y `qpnp-smb5-main`; el genérico `focaltech_fts_i2c.ko` está en la blocklist de `vendor_dlkm`
de sapphire) actualiza el firmware del chip cuando la versión del archivo no coincide con la
del chip. Si llegara a cargar el `.bin` de topaz, grabaría firmware con otra escala de
coordenadas (Y hasta ~48000 con máximo declarado 38399) y el táctil quedaría descalibrado.

Sustituido por el firmware de sapphire extraído de `/odm/firmware/` del teléfono (Lunaris
3.14): 69008 bytes, SHA-256 `71d109a91da619c94229d06e833e81f93e23851e7b7fdd851815d357d956f2eb`,
versión `0x2f` (la que reporta el chip en `0x2f`: `/proc/tp_info` →
`[Vendor]samsung,[FW]0x2f,[IC]ft3519t`). En el recovery probado la petición de firmware del
driver fallaba con `-2` durante el arranque y el chip quedaba en `0x2f`; con este archivo,
aunque la carga llegue a funcionar, la versión coincide con la del chip.

## Recompilar

```bash
cd ~/ofox/fox_12.1
source build/envsetup.sh
lunch twrp_topaz-eng
mka adbd recoveryimage
```

Si se cambia el build de FirstKernel que corre en `boot` (otra variante, fecha o
`LOCALVERSION`), hay que repetir la sustitución con los módulos de ese mismo build.
