<p align="center">
  <img src="img/logo.png" alt="Logo de ZarManager" width="220">
</p>

<p align="center">
  <a href="https://github.com/dfdx047/ZarManager/releases"><img src="https://img.shields.io/github/v/release/dfdx047/ZarManager?style=for-the-badge&color=2ecc71" alt="Release"></a>
  <a href="https://github.com/dfdx047/ZarManager/releases"><img src="https://img.shields.io/github/downloads/dfdx047/ZarManager/total?style=for-the-badge" alt="Downloads"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"></a>
  <a href="https://doc.qt.io/qtforpython-6/"><img src="https://img.shields.io/badge/Qt-PySide6-41CD52?style=for-the-badge&logo=qt&logoColor=white" alt="Qt"></a>
  <a href="https://ko-fi.com/dfdx047"><img src="https://img.shields.io/badge/Ko--fi-Apoyar-29abe0?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README.pt-BR.md">Português (Brasil)</a> | <strong>Español</strong>
</p>

# ZarManager

ZarManager nace porque una colección de copias de seguridad de videojuegos rara vez está en el formato que realmente necesitas. Una carpeta termina mezclando archivos `.zip`, imágenes `.iso`, descargas divididas de Xbox 360 y carpetas sueltas de juegos — y convertir todo eso en algo uniforme, jugable y eficiente en espacio suele implicar aprender media docena de herramientas de línea de comandos, cada una con sus propios parámetros y particularidades.

ZarManager es una interfaz de escritorio multiplataforma para todo ese proceso. Señala una carpeta y detecta qué es realmente cada archivo leyendo su cabecera (sin fiarse ciegamente de la extensión), calcula la cadena más corta de pasos hasta el formato de destino y ejecuta el motor adecuado en cada etapa — 7-Zip, extract-xiso, ZArchive, chdman, DolphinTool, PkgTool.Core o sus propios lectores nativos de contenedores de Xbox 360 — en segundo plano, con progreso real, pausa y cancelación.

## Interfaz

<p align="center">
  <img src="img/print1.png" alt="Pantalla Principal de ZarManager" width="49%">
  <img src="img/print2.png" alt="Configuración y Temas de ZarManager" width="49%">
</p>
<p align="center">
  <img src="img/print3.png" alt="Solución de Problemas y Verificación de Motores" width="49%">
  <img src="img/print4.png" alt="Pantalla Acerca de ZarManager" width="49%">
</p>

## Características

- **Detección de formato por magic bytes.** El pipeline inspecciona la cabecera de cada archivo en lugar de depender de la extensión — un `.iso` por sí solo no dice si el disco es de Xbox, GameCube, Wii o PS2. Tras cada paso el resultado se vuelve a identificar, permitiendo cadenas automáticas como `zip -> iso -> zar`.
- **Pipeline modular.** Cada motor es una etapa autorregistrada que declara qué consume y qué produce; el planificador encuentra la ruta más corta hasta el formato final.
- **Lectores nativos para contenedores de Xbox 360.** Los paquetes STFS (XBLA, DLC, actualizaciones de título, incluidas tablas de archivos de varios bloques) y las imágenes Games on Demand (GOD/SVOD) se procesan en Python puro — sin binarios externos que instalar ni nada que el antivirus pueda poner en cuarentena.
- **Resolución de carpetas envoltorio.** Las carpetas anidadas de contenedores (como `<title_id>/<tipo>/<paquete>`) se resuelven directamente a su contenido real, sin confundir carpetas de juegos ya extraídas que incluyan archivos auxiliares como `AvatarAwards`.
- **Resistencia frente a rutas largas en Windows.** Los directorios de trabajo intermedios cortos evitan duplicar nombres largos de juegos en carpetas anidadas, y una comprobación previa del límite `MAX_PATH` detiene la etapa antes de malgastar disco y muestra un error traducido y claro si el prefijo supera el límite de Windows.
- **Lotes transaccionales.** Todo el trabajo intermedio se escribe en una carpeta oculta dentro del destino para que la entrega final sea un movimiento atómico en el mismo sistema de archivos. Los originales solo se borran cuando el resultado final ya está a salvo en el destino.
- **Cancelación y pausa reales.** Cancelar detiene inmediatamente el motor en ejecución; pausar suspende el proceso en Linux y macOS.
- **Lotes en paralelo** con cola compartida y políticas de colisión seguras entre hilos (omitir, sustituir, renombrar automáticamente).
- **Cuatro temas y tres idiomas.** Temas Preto (negro), Branco (claro), Steam y Xbox, interfaz traducida por completo a **Español**, **English** y **Português (Brasil)** (con detección automática del idioma del sistema), efectos de sonido opcionales y opción para reducir animaciones.
- **Solución de problemas integrada.** Ayuda -> Verificar motores comprueba cada binario incluido, muestra su ruta y versión, y permite copiar el diagnóstico o abrir la carpeta de registros con un clic.

## Cadenas Soportadas

| Entrada | Detectado como | Resultado |
|---|---|---|
| `.zip`, `.rar`, `.7z` | Archivo comprimido | Extraído, reidentificado y encadenado |
| `.iso` de Xbox / Xbox 360 | XDVDFS | Extraído y comprimido a `.zar` |
| Título XBLA, DLC, actualización | Paquete STFS | Extraído de forma nativa y comprimido a `.zar` |
| Games on Demand (`data0000`, ...) | GOD / SVOD | Reconstruido de forma nativa, extraído y comprimido a `.zar` |
| Carpeta de juego | Carpeta de juego | `.zar` |
| `.iso` de GameCube / Wii | GameCube / Wii | `.rvz` (mediante `DolphinTool`) |
| `.iso`, `.cue` / `.gdi` de PS1 / PS2 | ISO9660 / Imagen de CD | `.chd` (mediante `chdman`) |
| `.pkg` de PS3 / PS4 | Paquete | Extraído y comprimido a `.zar` (mediante `PkgTool.Core`) |

Todos los motores externos anteriores se distribuyen dentro de `bin/` para Windows, Linux y macOS (salvo `PkgTool.Core` en macOS, omitido temporalmente por la validación estricta de codesign). Los contenedores de Xbox 360 (STFS y GOD/SVOD) no requieren ningún binario externo.

> **Nota:** Dos consideraciones técnicas están detalladas en [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). El lector de **Games on Demand (GOD/SVOD)** valida la geometría frente a la firma del disco y falla explícitamente si no coincide, aunque todavía sigue pendiente una validación amplia con paquetes comerciales. La extracción de **PKG** solo admite paquetes fPKG/debug; los paquetes comerciales de PS4 están cifrados y quedan fuera del alcance de las herramientas abiertas actuales.

## Instalación

- **Windows** — descarga `ZarManager-vX.Y.Z-Windows.zip` y descomprímelo en cualquier ubicación. Es una **carpeta portátil**: `ZarManager.exe` y la carpeta `bin` deben permanecer juntas. Si tu antivirus elimina algo de `bin`, añade toda la carpeta a las exclusiones.
- **Linux** — descarga el `.AppImage`, dale permiso de ejecución (`chmod +x ZarManager-*.AppImage`) y ejecútalo (requiere FUSE).
  > **Nota:** Los efectos de sonido de la interfaz pueden no sonar en algunas compilaciones AppImage de Linux según los plugins de QtMultimedia empaquetados; toda la aplicación sigue funcionando con normalidad. Consulta [CHANGELOG.md](CHANGELOG.md) para más detalles técnicos.
- **macOS** — descarga el `.dmg` y arrastra `ZarManager.app` a Aplicaciones. Gatekeeper marca los binarios sin firma de Apple; quita la cuarentena con `xattr -cr /Applications/ZarManager.app`.

La configuración se guarda en el directorio habitual del usuario (`%APPDATA%`, `~/.config` o `~/Library/Application Support`). Coloca un archivo vacío llamado `portable.txt` junto al ejecutable para guardar la configuración dentro de la propia carpeta del programa.

## Motores y Créditos de Terceros

ZarManager funciona como interfaz de flujo sobre motores de archivado de código abierto. Cada motor se distribuye como un programa independiente bajo su propia licencia:

- **[extract-xiso](https://github.com/XboxDev/extract-xiso)** — imágenes Xbox XDVDFS, por *XboxDev* (BSD-3-Clause).
- **[ZArchive](https://github.com/Exzap/ZArchive)** — formato `.zar` comprimido con zstd y acceso aleatorio, por *Exzap* / Cemu (MIT).
- **[7-Zip](https://www.7-zip.org/)** — extracción de archivos comprimidos (LGPL-2.1, con restricción unRAR).
- **[chdman](https://www.mamedev.org/)** (MAME) — compresión CHD para imágenes de CD y DVD (GPL-2.0-or-later).
- **[DolphinTool](https://dolphin-emu.org/)** — compresión RVZ para imágenes de GameCube y Wii (GPL-2.0-or-later).
- **[PkgTool.Core](https://github.com/maxton/LibOrbisPkg)** (LibOrbisPkg) — extracción de `.pkg` de PS3/PS4, por *maxton* (LGPL-3.0).
- **[PySide6](https://doc.qt.io/qtforpython-6/)** — interfaz de escritorio Qt 6 (LGPL-3.0).

Los lectores STFS y GOD/SVOD (Xbox 360) están implementados de forma nativa en ZarManager.

## Colaboradores

Gracias a todas las personas que contribuyeron con código, traducciones, reportes de errores y sugerencias para ZarManager:

- **[@ajnovillo](https://github.com/ajnovillo)** — corrección big-endian de la cadena de tabla de hash STFS ([#3](https://github.com/dfdx047/ZarManager/pull/3)), resolución de carpetas envoltorio de contenedores ([#4](https://github.com/dfdx047/ZarManager/pull/4)), navegación al hacer clic en la píldora activa ([#5](https://github.com/dfdx047/ZarManager/pull/5)), traducción completa al español ([#6](https://github.com/dfdx047/ZarManager/pull/6)), finales de línea LF para scripts de prueba ([#7](https://github.com/dfdx047/ZarManager/pull/7)), comprobación previa de límite `MAX_PATH` en Windows ([#8](https://github.com/dfdx047/ZarManager/pull/8)) y nombres cortos de trabajo intermedios ([#9](https://github.com/dfdx047/ZarManager/pull/9)).
- **[@schmurtzm](https://github.com/schmurtzm)** — reporte y análisis de errores por rutas largas anidadas durante la extracción XISO ([#11](https://github.com/dfdx047/ZarManager/issues/11)) y sugerencias de rendimiento ([#10](https://github.com/dfdx047/ZarManager/issues/10)).
- **[@Immersion95](https://github.com/Immersion95)** — reporte detallado con registros de errores de rutas largas y fallos de extracción XBLA/STFS ([#12](https://github.com/dfdx047/ZarManager/issues/12)).

## Desarrollo

```bash
git clone https://github.com/dfdx047/ZarManager.git
cd ZarManager
pip install -r requirements.txt
python app.py
```

La suite de pruebas funciona sin servidor gráfico — el núcleo no tiene ninguna dependencia de Qt, y las pruebas de humo de la interfaz funcionan tanto con PySide6 como con `tests/qt_stub`:

```bash
python tests/test_pipeline.py
python tests/test_stfs.py
python tests/test_god.py
python tests/test_path_limits.py
python tests/test_ui_smoke.py
```

Para regenerar los efectos de sonido de la interfaz, ejecuta `python tools/make_sfx.py`.

## Cómo Dar Crédito

Si haces un fork, redistribuyes o reutilizas código de ZarManager (sujeto a los términos no comerciales de [LICENSE](LICENSE)), conserva [LICENSE](LICENSE) y [NOTICE](NOTICE) intactos y acredita a:

- **DFD (dfdx047)** — [https://github.com/dfdx047/ZarManager](https://github.com/dfdx047/ZarManager)

Conserva todos los créditos de motores y bibliotecas de terceros indicados en [NOTICE](NOTICE).

## Licencia

ZarManager se publica bajo una **licencia no comercial** — puedes usarlo, copiarlo y modificarlo libremente para fines no comerciales; vender ZarManager o cualquier producto derivado está estrictamente prohibido. Consulta [LICENSE](LICENSE) para ver los términos completos.

Los motores incluidos conservan sus propias licencias, enumeradas arriba, en [NOTICE](NOTICE) y en la pantalla Acerca de de la aplicación.

> **Desarrollo asistido por IA:** la concurrencia, la sincronización de hilos en Qt, el manejo de errores, la documentación y el pipeline de empaquetado con Nuitka se depuraron, refinaron y documentaron con asistencia de IA.
