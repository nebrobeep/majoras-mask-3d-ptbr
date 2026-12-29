# 🇧🇷 Majora's Mask 3D — Brazilian Portuguese Translation

A fan-translation patch for **The Legend of Zelda: Majora's Mask 3D (USA)**. Apply it to files extracted from your own copy of the game. **This project does not include a ROM or game files.**

[⬇️ Download](https://github.com/nebrobeep/majoras-mask-3d-ptbr/releases/latest) · [Install](#-step-by-step-installation) · [Screenshots](#-see-it-in-game) · [FAQ](#-frequently-asked-questions) · [Português](README.md)

![Majora's Mask 3D dialogue using the Brazilian Portuguese translation](docs/screenshots/dialogo.webp)

| Language | Game | Version | Emulators |
|---|---|---|---|
| Brazilian Portuguese | Majora's Mask 3D — USA | v0.2.0 | DekUI 2.0+, Azahar, Citra |

## ✨ What you get

- **6,049 translated messages**, with natural dialogue, adapted wordplay, and character-specific voices.
- **Terminology consistent with official Zelda games in Brazilian Portuguese**, such as Rúpia, Fragmento de Coração, Cidade do Relógio, and Pousada Caldeirão.
- A **Windows and Linux installer** that validates your file and prevents applying an incompatible patch.
- Optional **PlayStation or Xbox button symbols** based on the connected controller (advanced feature; requires your own texture pack).

## 📥 Step-by-step installation

### 1. Download the project files

Open the **[latest release](https://github.com/nebrobeep/majoras-mask-3d-ptbr/releases/latest)**. Under *Assets*, download **Source code (zip)** and extract it to a folder on your computer. This archive includes the installer, tools, and patch.

> Do not download only `patch.json`: it is not the installer. You can also get the files from **Code → Download ZIP** on this GitHub page.

### 2. Get the game file

You need the original **`use.gmsg` file for the USA version**, extracted from your own copy of the game. This project does not include it. If you have not extracted it yet, follow the guide for your emulator or game-extraction tool.

### 3. Run the installer

You need **Python 3.8 or later**. Open a terminal in the folder you extracted and run:

**Windows**

```powershell
py install.py
```

**Linux**

```bash
python3 install.py
```

When prompted, enter the path to your `use.gmsg`. The installer creates `use.ptbr.gmsg` next to the original file. It checks compatibility before applying the translation; if the file does not match the expected USA version, it stops without applying the patch.

### 4. Add the translation to your emulator

**DekUI 2.0 or later**

Run the installer with `--mods` pointing to a temporary folder that is easy to find:

```powershell
py install.py --gmsg "C:\path\use.gmsg" --mods "C:\MM3D-PTBR"
```

On Linux:

```bash
python3 install.py --gmsg "/path/use.gmsg" --mods "/path/MM3D-PTBR"
```

In DekUI, import the `romfs` folder created inside `MM3D-PTBR/0004000000125500/romfs` under **General → Fan translation**, enable the translation, and restart the game. DekUI 2.0+ uses this importer; do not place a loose GMSG file in the `mods` folder.

**Azahar, Citra, or DekUI 1.x**

Pass the emulator's `load/mods` folder to the installer. It creates the required folder structure:

```bash
python3 install.py --gmsg "/path/use.gmsg" --mods "/path/to/load/mods"
```

On Windows, use `py` instead of `python3`. Then enable the Majora's Mask 3D mod/LayeredFS in the emulator. The file is installed at `load/mods/0004000000125500/romfs/message/us/use.gmsg`.

## 🖼️ See it in-game

| Dialogue | NPC conversation |
|---|---|
| ![Translated dialogue](docs/screenshots/dialogo.webp) | ![NPC conversation](docs/screenshots/dialogo-npc.webp) |

| Menu and instructions | Scene in Termina |
|---|---|
| ![Translated menu](docs/screenshots/menu.webp) | ![Scene in Termina](docs/screenshots/cena.webp) |

## 📖 Glossary samples

| Original | Translation |
|---|---|
| Rupee / Rupees | Rúpia / Rúpias |
| Heart Piece / Heart Container | Fragmento de Coração / Recipiente de Coração |
| Clock Town / Clock Tower | Cidade do Relógio / Torre do Relógio |
| Stock Pot Inn | Pousada Caldeirão |
| Song of Time / Great Fairy | Canção do Tempo / Grande Fada |

Names without an official localized version, such as Link, Zelda, Skull Kid, Kafei, Anju, and Termina, are unchanged.

## 🎮 PlayStation / Xbox button symbols

The `tools/controller_buttons.py` script can generate and apply button variants to HUD textures **from your own texture pack**. This is not required to install the translation. Requires Pillow (`pip install pillow`).

```bash
python3 tools/controller_buttons.py generate
python3 tools/controller_buttons.py apply --auto
```

On Windows, use `py` instead of `python3`. See `python3 tools/controller_buttons.py --help` for more options.

## ❓ Frequently asked questions

**Do I need a ROM, or does this project include the game?**

No. You need your own copy of the game and must extract `use.gmsg` from it. This repository contains only the patch and tools.

**Does the patch work with every game version?**

It was made for the **USA** version. Other regions or modified files may not be compatible; the installer checks for mismatches and stops rather than applying the patch.

**The installer reports mismatches or altered commands. What should I do?**

Make sure you selected the original USA `use.gmsg`. Do not use a file that has already been translated, modified, or taken from another region.

**Some DekUI messages still appear in English.**

Emulator messages (such as “Classic Saving”) are not part of the game and are not translated by this patch.

**Some textures still appear in another language.**

The patch translates in-game text, not textures from third-party HD packs. Disable *Use Custom Textures* to check.

**The game froze after mailing Kafei's letter / “Ka-ching!”**

The installer checks that control commands stay in their original sequence. If the problem persists, open an [issue](https://github.com/nebrobeep/majoras-mask-3d-ptbr/issues/new/choose) with your emulator, OS, and a screenshot.

**How do I report a bug or suggest a translation?**

Use [Report a bug](https://github.com/nebrobeep/majoras-mask-3d-ptbr/issues/new?template=bug.md) or [Suggest a translation](https://github.com/nebrobeep/majoras-mask-3d-ptbr/issues/new?template=sugestao.md). Include the emulator, OS, context, and a screenshot if possible.

## 🙏 Credits

- **Project, tools, and validation:** [nebrobeep](https://github.com/nebrobeep/majoras-mask-3d-ptbr).
- **Naturalness revision and official glossary (v0.2.0):** [@Zambesu](https://github.com/Zambesu), for [*Edição Amanhecer*](https://github.com/Zambesu/majoras-mask-3d-ptbr), a fork of this project whose naturalness and terminology improvements were partially incorporated into this release.
- **HD textures:** *MM 3D 4K 3.0b* by Henriko (distributed separately, not included here).
- *The Legend of Zelda: Majora's Mask 3D* and its characters: Nintendo.

## ⚖️ Disclaimer and license

Free fan project, not affiliated with Nintendo. This repository does not distribute a ROM or complete game data. Tools and installer are licensed under MIT; see [`LICENSE`](LICENSE).
