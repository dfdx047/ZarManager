<p align="center">
  <img src="img/logo.png" alt="ZarManager Logo" width="220">
</p>

<p align="center">
  <a href="https://github.com/dfdx047/ZarManager/releases"><img src="https://img.shields.io/github/v/release/dfdx047/ZarManager?style=for-the-badge&color=2ecc71" alt="Release"></a>
  <a href="https://github.com/dfdx047/ZarManager/releases"><img src="https://img.shields.io/github/downloads/dfdx047/ZarManager/total?style=for-the-badge" alt="Downloads"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"></a>
  <a href="https://doc.qt.io/qtforpython-6/"><img src="https://img.shields.io/badge/Qt-PySide6-41CD52?style=for-the-badge&logo=qt&logoColor=white" alt="Qt"></a>
  <a href="https://ko-fi.com/dfdx047"><img src="https://img.shields.io/badge/Ko--fi-Donate-29abe0?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>
</p>

<p align="center">
  <strong>English</strong> | <a href="README.pt-BR.md">Português (Brasil)</a> | <a href="README.es.md">Español</a>
</p>

# ZarManager

ZarManager exists because a game backup collection is rarely in the format you actually want it in. A folder ends up mixing `.zip` archives, raw `.iso` images, split Xbox 360 downloads, and loose game folders — and turning that into something consistent, playable, and space-efficient normally means juggling half a dozen command-line tools, each with its own flags and quirks.

ZarManager is a cross-platform desktop front-end for that entire workflow. Point it at a folder, and it identifies what each file actually is by reading its header (never blindly trusting the extension), calculates the shortest chain of steps to reach your target format, and runs the right engine for each step — 7-Zip, extract-xiso, ZArchive, chdman, DolphinTool, PkgTool.Core, or its own built-in Xbox 360 container readers — in the background, with real progress, pause, and cancel.

## Interface

<p align="center">
  <img src="img/print1.png" alt="ZarManager Main Workspace" width="49%">
  <img src="img/print2.png" alt="ZarManager Settings and Themes" width="49%">
</p>
<p align="center">
  <img src="img/print3.png" alt="ZarManager Troubleshooting and Engine Check" width="49%">
  <img src="img/print4.png" alt="ZarManager About Screen" width="49%">
</p>

## Features

- **Format detection by magic bytes.** The pipeline inspects file headers instead of relying on extensions — `.iso` alone cannot tell you whether a disc is Xbox, GameCube, Wii, or PS2. After each stage, the output is re-identified, allowing chains like `zip -> iso -> zar` to assemble automatically.
- **Modular pipeline.** Each engine is a self-registering stage declaring what it consumes and produces; a planner computes the shortest route to the target format.
- **Native Xbox 360 container readers.** STFS packages (XBLA, DLC, title updates, including multi-block file tables) and Games on Demand (GOD/SVOD) images are parsed in pure Python — no external binary to install and nothing an antivirus can quarantine.
- **Wrapper folder resolution.** Nested container folders (such as `<title_id>/<type>/<package>`) are resolved directly to their inner payload without confusing extracted game folders that contain auxiliary container files like `AvatarAwards`.
- **Windows long-path resilience.** Compact intermediate work directories avoid duplicating long game names inside nested scratch folders, and an upfront `MAX_PATH` budget check stops before wasting disk space and reports a clear localized error if a path prefix still exceeds Windows limits.
- **Transactional batches.** Intermediate work lives in a hidden folder inside the destination so final delivery is an atomic rename on the same filesystem. Originals are deleted only after the final output is safely delivered.
- **Real cancel and pause.** Cancelling interrupts the running engine immediately; pausing suspends the process on Linux and macOS.
- **Parallel batches** with a shared queue and thread-safe collision policies (skip, replace, auto-rename).
- **Four themes and three languages.** Pitch Black, Daylight, Steam, and Xbox themes, full interface translations in **English**, **Português (Brasil)**, and **Español** (with automatic system language detection), optional UI sound effects, and a reduce-motion toggle.
- **Built-in troubleshooting.** Help -> Check engines verifies every bundled binary, displays its path and version, and lets you copy diagnostics or open the log folder in one click.

## Supported Chains

| Input | Detected as | Result |
|---|---|---|
| `.zip`, `.rar`, `.7z` | Archive | Extracted, then re-identified and chained |
| Xbox / Xbox 360 `.iso` | XDVDFS | Extracted, then compressed to `.zar` |
| XBLA title, DLC, title update | STFS package | Extracted natively, then compressed to `.zar` |
| Games on Demand (`data0000`, ...) | GOD / SVOD | Rebuilt natively, extracted, then compressed to `.zar` |
| Game folder | Game folder | `.zar` |
| GameCube / Wii `.iso` | GameCube / Wii | `.rvz` (via `DolphinTool`) |
| PS1 / PS2 `.iso`, `.cue` / `.gdi` | ISO9660 / CD image | `.chd` (via `chdman`) |
| PS3 / PS4 `.pkg` | Package | Extracted, then compressed to `.zar` (via `PkgTool.Core`) |

Every external engine above ships inside `bin/` for Windows, Linux, and macOS (except `PkgTool.Core` on macOS, temporarily omitted due to strict codesign validation). Xbox 360 containers (STFS and GOD/SVOD) require no external binary.

> **Note:** Two caveats are detailed in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). **Games on Demand (GOD/SVOD)** geometry detection validates against the disc signature and fails loudly if unmatched, though retail-package verification is still ongoing. **PKG** extraction supports fPKG/debug packages only; retail PS4 packages are encrypted and out of scope for current open-source tools.

## Installation

- **Windows** — download `ZarManager-vX.Y.Z-Windows.zip` and extract it anywhere. It is a **portable folder**: `ZarManager.exe` and the `bin` folder must stay together. If your antivirus removes anything inside `bin`, add the entire folder to your exclusions.
- **Linux** — download the `.AppImage`, make it executable (`chmod +x ZarManager-*.AppImage`), and run it (requires FUSE).
  > **Note:** UI sound effects may remain silent on some Linux AppImage builds depending on bundled QtMultimedia plugins; the application itself remains fully functional. See [CHANGELOG.md](CHANGELOG.md) for technical details.
- **macOS** — download the `.dmg` and drag `ZarManager.app` to Applications. Gatekeeper flags unsigned binaries; clear the quarantine attribute with `xattr -cr /Applications/ZarManager.app`.

Settings are stored in your standard user config directory (`%APPDATA%`, `~/.config`, or `~/Library/Application Support`). Place an empty `portable.txt` file next to the executable to store settings inside the application folder instead.

## Engines and Third-Party Credits

ZarManager is a workflow front-end around open-source archival engines. Each engine is distributed as a separate program under its own license:

- **[extract-xiso](https://github.com/XboxDev/extract-xiso)** — Xbox XDVDFS images, by *XboxDev* (BSD-3-Clause).
- **[ZArchive](https://github.com/Exzap/ZArchive)** — seekable zstd-compressed `.zar` archive format, by *Exzap* / Cemu (MIT).
- **[7-Zip](https://www.7-zip.org/)** — archive extraction (LGPL-2.1, with the unRAR restriction).
- **[chdman](https://www.mamedev.org/)** (MAME) — CHD compression for CD and DVD images (GPL-2.0-or-later).
- **[DolphinTool](https://dolphin-emu.org/)** — RVZ compression for GameCube and Wii images (GPL-2.0-or-later).
- **[PkgTool.Core](https://github.com/maxton/LibOrbisPkg)** (LibOrbisPkg) — PS3/PS4 `.pkg` extraction, by *maxton* (LGPL-3.0).
- **[PySide6](https://doc.qt.io/qtforpython-6/)** — Qt 6 desktop interface (LGPL-3.0).

STFS and GOD/SVOD (Xbox 360) readers are implemented natively in ZarManager.

## Contributors

Thank you to everyone who contributed code, translations, bug reports, and ideas to ZarManager:

- **[@ajnovillo](https://github.com/ajnovillo)** — STFS big-endian hash-table chain fix ([#3](https://github.com/dfdx047/ZarManager/pull/3)), wrapper folder payload resolution ([#4](https://github.com/dfdx047/ZarManager/pull/4)), active pill-click navigation ([#5](https://github.com/dfdx047/ZarManager/pull/5)), full Spanish localization ([#6](https://github.com/dfdx047/ZarManager/pull/6)), LF line-ending enforcement for test scripts ([#7](https://github.com/dfdx047/ZarManager/pull/7)), Windows `MAX_PATH` budget check ([#8](https://github.com/dfdx047/ZarManager/pull/8)), and short scratch filenames ([#9](https://github.com/dfdx047/ZarManager/pull/9)).
- **[@schmurtzm](https://github.com/schmurtzm)** — bug report and analysis of nested long-path failures during XISO extraction ([#11](https://github.com/dfdx047/ZarManager/issues/11)) and workflow performance feedback ([#10](https://github.com/dfdx047/ZarManager/issues/10)).
- **[@Immersion95](https://github.com/Immersion95)** — detailed bug report and logs covering long-path conversion failures and XBLA/STFS extraction errors ([#12](https://github.com/dfdx047/ZarManager/issues/12)).

## Development

```bash
git clone https://github.com/dfdx047/ZarManager.git
cd ZarManager
pip install -r requirements.txt
python app.py
```

The test suite runs without requiring a display server — the core has zero Qt dependency, and UI smoke tests can run against either PySide6 or `tests/qt_stub`:

```bash
python tests/test_pipeline.py
python tests/test_stfs.py
python tests/test_god.py
python tests/test_path_limits.py
python tests/test_ui_smoke.py
```

To regenerate the UI sound effects, run `python tools/make_sfx.py`.

## How to Credit

If you fork, redistribute, or reuse code from ZarManager (subject to the non-commercial terms in [LICENSE](LICENSE)), keep [LICENSE](LICENSE) and [NOTICE](NOTICE) intact and credit:

- **DFD (dfdx047)** — [https://github.com/dfdx047/ZarManager](https://github.com/dfdx047/ZarManager)

Preserve all third-party engine and library credits listed in [NOTICE](NOTICE).

## License

ZarManager is released under a **non-commercial license** — you may use, copy, and modify it freely for non-commercial purposes; selling ZarManager or any derived product is strictly prohibited. See [LICENSE](LICENSE) for the full terms.

The bundled engines retain their respective licenses, listed above, in [NOTICE](NOTICE), and in the in-app About screen.

> **AI-assisted development:** concurrency, Qt thread synchronization, error handling, documentation, and the Nuitka packaging pipeline were debugged, refined, and documented with AI assistance.
