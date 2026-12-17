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

## Recompilar

```bash
cd ~/ofox/fox_12.1
source build/envsetup.sh
lunch twrp_topaz-eng
mka adbd recoveryimage
```

Si se cambia el build de FirstKernel que corre en `boot` (otra variante, fecha o
`LOCALVERSION`), hay que repetir la sustitución con los módulos de ese mismo build.
