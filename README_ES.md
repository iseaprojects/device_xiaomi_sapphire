# OrangeFox Recovery R12.0 — Xiaomi Redmi Note 13 4G (`sapphire` / `sapphiren`)

Recovery **no oficial** de OrangeFox (base R12.1, versión interna R12.0) para el
Xiaomi Redmi Note 13 4G (`sapphire` / `sapphiren`, SM6225-AD).

> **Dispositivos soportados:** solo `sapphire` y `sapphiren`.
> **No lo flashes en `topaz`, `tapas`, `creek` ni otros modelos.**

Documentación en inglés: [README.md](README.md) · Créditos completos:
[CREDITS.md](CREDITS.md) · Notas técnicas:
[FIRSTKERNEL-6.18-PORT.md](FIRSTKERNEL-6.18-PORT.md)

---

## Estado

- **Tipo:** build comunitaria, no oficial (`Unofficial`).
- **Arquitectura:** recovery **sin módulos `.ko` empaquetados**. Usa los módulos
  de `vendor_boot` y `vendor_dlkm` instalados en el teléfono, del mismo kernel
  que está en `boot`.
- **Device tree:** `device/xiaomi/sapphire` — producto `twrp_sapphire`, target
  `twrp_sapphire-eng`, rama `sapphire`.
- **Release:** `OrangeFox-R12.0-Unofficial-sapphire.zip` y
  `recovery-sapphire.img` — ver [Releases](https://github.com/iseaprojects/device_xiaomi_sapphire/releases).
- **Validación:** compilada con el device tree propio de sapphire, probada en
  QEMU aarch64 con el kernel real FirstKernel 6.18.68 (lista
  `modules.load.recovery` actual y corregida), auditada como ramdisk/ZIP
  (0 `.ko`, firmware táctil, créditos, instalador firmado) y flasheada en
  `recovery_b` en un sapphire real (Android 16 arrancó normal después). La
  prueba completa de recovery en hardware se hizo sobre la build base sin `.ko`
  `b760282e…`, que comparte la misma lógica de recovery/módulos. Detalle en
  [RELEASE-NOTES.md](RELEASE-NOTES.md).

### Build actual

| Archivo | Tamaño | SHA-256 |
|---|---:|---|
| `OrangeFox-R12.0-Unofficial-sapphire.zip` | 62986275 bytes | `2ab5946ff985a521f230014b5d909c2882fadbc26ab4fa89f57b565b7d8e03b8` |
| `recovery-sapphire.img` | 104857600 bytes | `44428dc778bc61ca86ea5b47b2aa5a454d4dea2b5f1528719a45ba54993336e7` |

El ZIP está firmado con las claves de test del árbol OrangeFox (`META-INF/CERT.*`),
tiene el instalador nativo configurado para `TARGET_DEVICE="sapphire"` /
`TARGET_DEVICE_ALT="sapphiren"`, incluye `CREDITS.txt` en la raíz y contiene el
mismo `recovery.img`. El `.img` es un ramdisk para la partición `recovery` de la
ranura activa; **no incluye kernel**.

---

## Características

- Descifrado FBE / `metadata` y soporte de `/data` F2FS con encriptación (sin
  formatear ni borrar datos).
- Dispositivo A/B con `vendor_boot`, `init_boot`, `dtbo` y `vendor_dlkm`.
- ADB, MTP, sideload, OTG USB, microSD, fastbootd, backup/restore, flash de ZIP e
  imágenes, gestor de apps y addons de OrangeFox.
- Pantalla y táctil de sapphire (driver `focaltech_ts_i2c`, firmware v0x2f).
- Batería/charging con perfil QG de sapphire (`qcom-qpnp-qg` + módulos de
  autenticación de batería).
- Vibrador vía HAL AIDL y linterna.
- Créditos comunitarios dentro del recovery (**Ajustes → Acerca de → Créditos**),
  mantenedor **IseaMan** en «Acerca de» y `CREDITS.txt` en la raíz del ZIP.

---

## Compatibilidad

| Kernel / ROM en `boot` + `vendor_boot` | Estado | Notas |
|---|---|---|
| **FirstKernel 6.18.x** (`Angelpro09xd/FirstKernel-4-Sapphire`), incluidas builds actuales 6.18.68 | Funciona sin pasos extra | El manifiesto `/lib/modules/6.18/` corrige la lista de primera etapa de FirstKernel y TWRP carga el resto desde `vendor_dlkm`. |
| **FirstKernel 6.18.x con el parche de kernel aplicado** | Funciona | El manifiesto sigue siendo válido y elimina la dependencia de la lista de recovery del `vendor_boot`. |
| **Kernel stock 5.15** (HyperOS / Lunaris 3.14 u otras ROM basadas en stock) | Compatible | El manifiesto 6.18 se ignora; se usan los módulos del `vendor_boot` stock. Se agradecen reportes de la comunidad. |
| Otros kernels 6.18 personalizados | Depende de sus nombres de módulos | Si derivan de FirstKernel suelen coincidir. Si cambia el conjunto de módulos, regenera el manifiesto con `tools/gen_stage1_manifest.py`. |
| Kernel 5.15 con módulos de FirstKernel, o kernel 6.18 con `vendor_boot`/`vendor_dlkm` de otra build | **No compatible** | Nunca mezcles stacks de kernel: `vermagic` y los CRCs de modversions deben coincidir entre `boot`, `vendor_boot` y `vendor_dlkm`. |

Requisitos:

- Bootloader desbloqueado y un recovery personalizado ya instalado (o acceso a
  fastboot).
- Copia de seguridad de las particiones de arranque (`boot`, `vendor_boot`,
  `dtbo`, `vbmeta`, `recovery`, `init_boot`) antes de flashear nada.
- Kernel, módulos de `vendor_boot` y `vendor_dlkm` deben ser del **mismo build**.

---

## Instalación

> **Respaldo primero.** Guarda tu recovery actual (y las particiones de arranque
> si es tu primera vez) y no formatees `/data`. Este recovery no necesita borrar
> datos para funcionar y mantiene la encriptación.

### Método A — Desde OrangeFox/TWRP existente (recomendado)

1. Copia `OrangeFox-R12.0-Unofficial-sapphire.zip` al teléfono.
2. Entra al recovery actual y flashea el ZIP como uno normal, **sin wipes**.
3. Reinicia a recovery. El instalador de OrangeFox escribe la imagen en la
   partición `recovery` de la ranura activa y valida que el dispositivo sea
   `sapphire` o `sapphiren`.

### Método B — Desde bootloader con fastboot

Usa `recovery-sapphire.img` (solo ramdisk, sin kernel embebido). Comprueba tu
ranura activa y flashea **solo** la partición `recovery` de esa ranura:

```bash
fastboot getvar current-slot          # por ejemplo: b
fastboot flash recovery_b recovery-sapphire.img
```

(Si tu ranura activa es `_a`, usa `recovery_a`.)

- **No uses `fastboot boot`** con esta imagen: es un ramdisk sin kernel y debe
  arrancar con el kernel de `boot` y el `vendor_boot` del teléfono.
- No toques `boot`, `vendor_boot`, `dtbo`, `vbmeta` ni `init_boot` para instalar
  este recovery.

Después del primer arranque, deja que el recovery termine de iniciar; si el
táctil no responde al principio, espera a que carguen los módulos de
`vendor_dlkm`.

### Volver al recovery anterior

```bash
fastboot flash recovery_b /ruta/a/tu/recovery_b.img
```

---

## Cómo funciona

Android `init` de primera etapa busca módulos en:

1. Un directorio versionado `/lib/modules/<mayor>.<menor>` que coincida con el
   kernel en ejecución.
2. Si no existe, el directorio plano `/lib/modules` que aporta el `vendor_boot`.

Este recovery **no contiene ningún `.ko`**:

- Para kernels **6.18**, `prebuilt/stage1-manifest-6.18/` se instala en el ramdisk
  como `/lib/modules/6.18/`. Contiene solo `modules.load.recovery`, `modules.dep`,
  `modules.softdep` y `modules.blocklist`. Su `modules.dep` usa rutas absolutas
  (`/lib/modules/foo.ko: …`) para que `libmodprobe` cargue los archivos regulares
  reales del `vendor_boot` instalado. La lista elimina `xiaomi_touch.ko` y
  `focaltech_fts_i2c.ko`, que chocan con `xiaomi_touch_game.ko` /
  `focaltech_ts_i2c.ko` en las builds actuales de FirstKernel 6.18 y dejan el
  recovery en un bucle en el logo.
- Para kernels **5.15** (stock), el directorio `6.18` no coincide y `init` usa el
  `/lib/modules` plano del `vendor_boot` stock.
- En la **segunda etapa**, TWRP monta `/vendor` y `/vendor_dlkm` y carga la lista
  `TW_LOAD_VENDOR_MODULES` de `device.mk` (táctil, batería, autenticación de
  batería, USB, display, cámara, vibrador, etc.), incluidos los 5 módulos de
  autenticación de batería y el stack táctil de sapphire.

### Por qué existe el manifiesto 6.18

El `modules.load.recovery` de `stage1` de FirstKernel 6.18 actual incluye a la vez
`xiaomi_touch.ko` y `xiaomi_touch_game.ko`, que exportan los mismos símbolos con
CRCs de modversions distintos. El `init` de primera etapa carga la lista en modo
estricto y aborta con `exports duplicate symbol get_xiaomi_touch_class`, dejando
el recovery en un bucle en el logo. Además, el `stage1` del `vendor_boot` de
FirstKernel no incluye los 5 módulos de autenticación de batería (están en
`vendor_dlkm` y TWRP los carga después).

El manifiesto resuelve ambos problemas **sin modificar el kernel ni el
`vendor_boot`** y sin empaquetar `.ko`. También hay un parche para el repo de
FirstKernel en
[`kernel-patches/firstkernel-6.18-stage1-touch-fix.patch`](kernel-patches/firstkernel-6.18-stage1-touch-fix.patch)
y un script opcional para parchear un ZIP AnyKernel3 ya descargado en
[`tools/patch_firstkernel_ak3.py`](tools/patch_firstkernel_ak3.py); ninguno es
necesario para usar este recovery.

### Regenerar el manifiesto

Si una build nueva de FirstKernel 6.18 cambia el conjunto de módulos de `stage1`:

```bash
python3 tools/gen_stage1_manifest.py /ruta/a/lib/modules prebuilt/stage1-manifest-6.18
# Por defecto elimina xiaomi_touch.ko y focaltech_fts_i2c.ko; usa --drop/--blocklist para ajustar.
```

El generador solo lee metadatos y nunca copia un `.ko`.

### Diferencias respecto al árbol base OrangeFox `topaz`

- **Cero `.ko` en el ramdisk:** se eliminaron los 379 módulos de FirstKernel y los
  dos `.ko` sueltos del árbol base anterior.
- **Firmware táctil de sapphire:**
  `prebuilt/vendor/firmware/focaltech_ts_fw_samsung_ft3519t.bin` (versión `0x2f`,
  69008 bytes, SHA-256
  `71d109a91da619c94229d06e833e81f93e23851e7b7fdd851815d357d956f2eb`),
  extraído de `/odm/firmware/` de Lunaris 3.14.
- **Device tree full sapphire:** `device/xiaomi/sapphire`, producto
  `twrp_sapphire` (`twrp_sapphire.mk`, `fox_sapphire.mk`),
  `TARGET_OTA_ASSERT_DEVICE := sapphire,sapphiren`, `board-info.txt` con
  `require board=sapphire|sapphiren`, `unified-script.sh` limitado a
  sapphire/sapphiren y librerías internas `libgptutils*.sapphire`. El ZIP sale
  nativamente como `OrangeFox-R12.0-Unofficial-sapphire.zip` con
  `FOX_DEVICE="sapphire"`.
- **Branding y créditos:** mantenedor `OF_MAINTAINER := IseaMan` en `device.mk`,
  créditos instalados en `/twres/credits.txt` y `CREDITS.txt` añadido al ZIP por
  `tools/orangefox_sapphire_branding.sh` (callback de build).
- **Sin cambios en su mayoría:** `BoardConfig.mk`, `fox_sapphire.mk`,
  `recovery.fstab`, `twrp.flags` y DTB/DTBO; solo se actualizó
  `ro.display.series` en `system.prop` a `Redmi Note 13 4G`.

Historial técnico completo: [FIRSTKERNEL-6.18-PORT.md](FIRSTKERNEL-6.18-PORT.md).

---

## Compilación

Requisitos: árbol OrangeFox `fox_12.1` (Linux/WSL2 sobre ext4, no uses `/mnt/c`
para compilar) y este device tree en `device/xiaomi/sapphire`.

```bash
cd ~/ofox/fox_12.1
source build/envsetup.sh
lunch twrp_sapphire-eng
mka adbd recoveryimage
```

Salidas en `out/target/product/sapphire/`:

- `recovery.img` (imagen para la partición `recovery`, sin kernel).
- `OrangeFox-R12.0-Unofficial-sapphire.zip` (instalador firmado con las claves
  de test del árbol; ya incluye `CREDITS.txt`, el mantenedor `IseaMan` y el
  instalador restringido a `sapphire`/`sapphiren`).

Para publicar la release comunitaria:

```bash
cp out/target/product/sapphire/recovery.img recovery-sapphire.img
sha256sum recovery-sapphire.img \
          out/target/product/sapphire/OrangeFox-R12.0-Unofficial-sapphire.zip \
          > SHA256SUMS.txt
```

El build usa `tools/orangefox_sapphire_branding.sh` vía
`FOX_LOCAL_CALLBACK_SCRIPT` (exportado en `vendorsetup.sh`) para copiar
`prebuilt/credits.txt` al ramdisk y `CREDITS.txt` al ZIP; el nombre del producto
y del instalador ya son de sapphire de forma nativa. Si cambias archivos de
`prebuilt/` (créditos, firmware, manifiesto), fuerza la reconstrucción borrando
el timestamp de `miui_prebuilt` y los ramdisks/imagen:

```bash
O=out/target/product/sapphire
rm -f "$O/recovery/root/miui_prebuilt-timestamp" \
      "$O/obj/FAKE/miui_prebuilt_intermediates/miui_prebuilt-timestamp" \
      "$O/ramdisk-recovery.cpio" "$O/ramdisk-recovery.img" \
      "$O/recovery.img" "$O/OrangeFox-R12.0-Unofficial-sapphire.zip"
mka adbd recoveryimage
```

---

## Solución de problemas

- **Bucle en el logo / reinicio a bootloader:** normalmente indica que el kernel
  de `boot` y los módulos de `vendor_boot`/`vendor_dlkm` no son del mismo build,
  o que un kernel 6.18 muy distinto tiene nombres de módulos diferentes. Flashea
  el `vendor_boot`/`vendor_dlkm` correspondientes al kernel (o vuelve al recovery
  anterior) y, si es un kernel 6.18 nuevo, regenera el manifiesto.
- **Táctil sin respuesta:** verifica que el kernel sea compatible con
  `focaltech_ts_i2c.ko` de sapphire y que `TW_LOAD_VENDOR_MODULES` cargue el stack
  táctil desde `vendor_dlkm`. No uses el driver genérico `focaltech_fts_i2c.ko`
  (está blocklisted en sapphire `vendor_dlkm`).
- **Batería sin capacidad o sin temperatura:** TWRP carga los módulos de
  autenticación de batería desde `vendor_dlkm` en la segunda etapa; si el kernel
  no los tiene en `vendor_dlkm`, el perfil QG no puede inicializar.
- **El ZIP no flashea:** verifica que el archivo coincida con `SHA256SUMS.txt`,
  que el teléfono sea `sapphire`/`sapphiren` y que el recovery tenga la ranura
  activa correcta. El instalador rechaza otros codenames.

Para reportar un fallo, incluye modelo/codename, build y versión del kernel
(`uname -a`), ROM, hash de la release y, si puedes, `/tmp/recovery.log`.

---

## Limitaciones conocidas

- Build **no oficial** firmada con las claves de test del árbol OrangeFox; no es
  una release oficial de OrangeFox.
- El manifiesto de primera etapa es específico de la versión mayor.menor **6.18**
  y de los nombres de módulos de FirstKernel 6.18. No empaqueta binarios, pero un
  kernel 6.18 con un conjunto de módulos incompatible puede requerir regenerarlo.
- El camino de kernel stock 5.15 usa el `vendor_boot` del teléfono; no se pudo
  completar una prueba de arranque completa en QEMU porque el kernel stock
  depende de hardware real (el camino de metadatos planos sí se verificó). Se
  agradecen pruebas de la comunidad en stock/Lunaris.
- El device tree es `device/xiaomi/sapphire` y el target de compilación es
  `twrp_sapphire-eng`; está preparado solo para **sapphire/sapphiren**. No lo
  uses en `topaz`, `tapas`, `creek` ni otros modelos.
- Este proyecto no modifica la ROM ni rootifica el sistema; los addons incluidos
  (Magisk/ksud) son los de OrangeFox. Haz siempre backup antes de flashear.

---

## Créditos y licencias

Lista completa en [CREDITS.md](CREDITS.md).

- **IseaMan (`iseaprojects`)** — port a sapphire, device tree propio
  `device/xiaomi/sapphire`, integración del recovery sin `.ko`, manifiesto 6.18,
  pruebas, documentación, builds y mantenimiento.
- **Agentes de IA** — **Claude (Anthropic)** por la revisión del enfoque
  comunitario sin módulos; **agentes de IA de OpenCode** por apoyo de ingeniería,
  depuración del bootloop 6.18, validación en QEMU, generación del manifiesto y
  documentación.
- **Angel (`Angelpro09xd`)** — [FirstKernel-4-Sapphire](https://github.com/Angelpro09xd/FirstKernel-4-Sapphire),
  kernel 6.18 para sapphire, ZIP AnyKernel3 y ayuda técnica durante el port.
- **OrangeFox Recovery Project** — recovery, interfaz, instalador y árbol base
  OrangeFox (`device/xiaomi/topaz` en la base original); MrYacha, fordownloads,
  DarthJabba9, Ctapchuk y colaboradores.
- **TeamWin Recovery Project (TWRP)** — base técnica y colaboradores.
- **Darth9 / OrangeFox topaz tree** y **chickendrop89** — árbol original
  `orangefox_device_xiaomi_tapas`.
- **Lunaris 3.14** — ROM stock de referencia para el firmware táctil y los
  metadatos de módulos de `vendor_boot`/`vendor_dlkm`.
- **Allenbv** y la comunidad sapphire — aportes, pruebas y apoyo.

El device tree y los scripts de este repositorio se distribuyen bajo
**GPL-3.0-or-later**, en línea con OrangeFox. Los blobs propietarios de Xiaomi y
terceros conservan sus licencias originales. FirstKernel es GPL-2.0; si
redistribuyes un ZIP parcheado, enlaza la fuente correspondiente del kernel.

Repositorio: [iseaprojects/device_xiaomi_sapphire](https://github.com/iseaprojects/device_xiaomi_sapphire)
