# Instalación — OrangeFox R12.0 para Redmi Note 13 4G (`sapphire` / `sapphiren`)

**English:** [INSTALL.md](INSTALL.md) · Volver a [README_ES.md](README_ES.md)

> **Respaldo primero.** Guarda tu recovery actual (y las particiones de arranque
> si es tu primera vez) y no formatees `/data`. Este recovery no necesita borrar
> datos para funcionar y mantiene la encriptación.

## Requisitos

- Bootloader desbloqueado y un recovery personalizado ya instalado, o acceso a
  fastboot.
- Copia de seguridad de las particiones de arranque (`boot`, `vendor_boot`,
  `dtbo`, `vbmeta`, `recovery`, `init_boot`) antes de flashear nada.
- Kernel, módulos de `vendor_boot` y `vendor_dlkm` del **mismo build**. Nunca
  mezcles stacks de kernel.

## Método A — Desde OrangeFox/TWRP existente (recomendado)

1. Copia `OrangeFox-R12.0-Unofficial-sapphire.zip` al teléfono.
2. Entra al recovery actual y flashea el ZIP como uno normal, **sin wipes**.
3. Reinicia a recovery. El instalador de OrangeFox escribe la imagen en la
   partición `recovery` de la ranura activa y valida que el dispositivo sea
   `sapphire` o `sapphiren`.

## Método B — Desde bootloader con fastboot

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

## Volver al recovery anterior

```bash
fastboot flash recovery_b /ruta/a/tu/recovery_b.img
```

## Solución de problemas

- **Bucle en el logo / reinicio a bootloader:** normalmente indica que el kernel
  de `boot` y los módulos de `vendor_boot`/`vendor_dlkm` no son del mismo build,
  o que un kernel 6.18 muy distinto tiene nombres de módulos diferentes. Flashea
  el `vendor_boot`/`vendor_dlkm` correspondientes al kernel (o vuelve al recovery
  anterior) y, si es un kernel 6.18 nuevo, regenera el manifiesto (ver
  [TECHNICAL.md](TECHNICAL.md)).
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
- Dispositivos soportados: solo **sapphire/sapphiren**. No lo uses en `topaz`,
  `tapas`, `creek` ni otros modelos.
- Este proyecto no modifica la ROM ni rootifica el sistema; los addons incluidos
  (Magisk/ksud) son los de OrangeFox. Haz siempre backup antes de flashear.
