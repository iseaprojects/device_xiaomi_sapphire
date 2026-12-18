# Créditos — OrangeFox R12.0 Sapphire Community Edition

Build comunitaria **no oficial** de OrangeFox Recovery R12.0 para el Xiaomi
Redmi Note 13 4G (`sapphire` / `sapphiren`, SM6225-AD).

Este proyecto existe gracias a:

## Autoría y mantenimiento

- **IseaMan (`iseaprojects`)** — port a sapphire, integración del recovery sin
  módulos `.ko`, manifiesto de primera etapa 6.18, pruebas, documentación,
  builds y mantenimiento del device tree
  ([device_xiaomi_sapphire](https://github.com/iseaprojects/device_xiaomi_sapphire))
  en `device/xiaomi/sapphire`.

## Agentes de IA

- **Claude (Anthropic)** — revisión del enfoque comunitario de un recovery sin
  `.ko` empaquetados y de la carga de módulos desde `vendor_boot`/`vendor_dlkm`.
- **Agentes de IA de OpenCode** — apoyo en ingeniería, depuración del bootloop
  de FirstKernel 6.18, validación en QEMU, generación del manifiesto 6.18,
  empaquetado y documentación.

## Kernel y ayuda técnica

- **Angel (`Angelpro09xd`)** — [FirstKernel-4-Sapphire](https://github.com/Angelpro09xd/FirstKernel-4-Sapphire),
  kernel 6.18 para sapphire, ZIP AnyKernel3 y ayuda técnica durante el port.

## Bases y comunidad

- **OrangeFox Recovery Project** — recovery, interfaz, instalador y árbol base
  OrangeFox (`device/xiaomi/topaz` en la base original del port); equipo y
  colaboradores: MrYacha, fordownloads, DarthJabba9, Ctapchuk y el resto de
  contribuidores.
- **TeamWin Recovery Project (TWRP)** — base técnica de recovery y módulos
  (TWRP Team y colaboradores).
- **Darth9 / OrangeFox topaz tree** y **chickendrop89** — árbol original
  `orangefox_device_xiaomi_tapas`.
- **Lunaris 3.14** — ROM stock tomada como referencia para el firmware táctil de
  sapphire y los metadatos de módulos de `vendor_boot`/`vendor_dlkm`.
- **Allenbv** y la **comunidad sapphire** — pruebas, reportes y apoyo.

## Créditos mostrados dentro del recovery

El recovery incluye esta lista en **Ajustes → Acerca de → Créditos**
(`/twres/credits.txt`), generada desde `prebuilt/credits.txt`. El instalador ZIP
incluye además `CREDITS.txt` en su raíz y el mantenedor del build aparece como
**IseaMan** en la pantalla «Acerca de».

## Licencias

- Device tree, scripts y documentación de este repositorio:
  **GPL-3.0-or-later** (texto completo en [LICENSE](LICENSE)), en línea con
  OrangeFox.
- OrangeFox / TWRP: sus licencias originales (GPL y Apache-2.0 según el
  componente).
- FirstKernel: **GPL-2.0**. Si redistribuyes un ZIP de FirstKernel parcheado con
  `tools/patch_firstkernel_ak3.py`, enlaza la fuente correspondiente del kernel.
- Los blobs propietarios de Xiaomi y de terceros conservan sus licencias
  originales.

---

# Credits — OrangeFox R12.0 Sapphire Community Edition

Unofficial community build for the Xiaomi Redmi Note 13 4G (`sapphire` /
`sapphiren`).

- **IseaMan (`iseaprojects`)** — sapphire port, dedicated
  `device/xiaomi/sapphire` tree, module-less recovery architecture, 6.18 stage1
  manifest, testing, documentation, builds and maintenance.
- **AI agents** — Claude (Anthropic) for the module-less community design review;
  OpenCode AI agents for engineering assistance, debugging, QEMU validation,
  manifest generation, packaging and documentation.
- **Angel (`Angelpro09xd`)** — FirstKernel-4-Sapphire 6.18 kernel, AnyKernel3
  ZIP and technical help.
- **OrangeFox Recovery Project**, **TeamWin Recovery Project (TWRP)**, the
  OrangeFox `topaz` base tree, **chickendrop89** (`tapas` base tree), **Lunaris 3.14**,
  **Allenbv** and the **sapphire community** — base work, reference data, testing
  and support.

Device tree, scripts and docs are distributed under **GPL-3.0-or-later**.
FirstKernel is **GPL-2.0**; Xiaomi/third-party blobs keep their original licenses.
