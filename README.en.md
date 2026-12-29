# 🇧🇷 PT-BR Translation — The Legend of Zelda: Majora's Mask 3D

![Language](https://img.shields.io/badge/language-PT--BR-2e7d32)
![Game](https://img.shields.io/badge/game-3DS%20USA-b71c1c)
![Version](https://img.shields.io/badge/version-v0.2.0-6a1b9a)
![Python](https://img.shields.io/badge/python-3.8%2B-3776ab)
![License](https://img.shields.io/badge/tools-MIT-6a1b9a)

Fan translation patch for the **USA** version of Majora's Mask 3D, applied to your own game files. Built for **DekUI 2.0+** (also works with Azahar/Citra via LayeredFS). No ROM or game data is distributed.

![In-game dialogue](docs/screenshots/dialogo.webp)

## What's new in v0.2.0

- **6,049 translated messages** (98.3%), validated with **0 segment mismatches and 0 altered control commands** against the original `use.gmsg`.
- **Official Zelda PT-BR glossary** (Rúpia, Fragmento de Coração, Recipiente de Coração, Cidade do Relógio, Pousada Caldeirão…) and natural, character-faithful dialogue.
- **PlayStation (✖ ● □ △) / Xbox (A B X Y) button symbols based on the connected controller** via `tools/controller_buttons.py`.
- **Title screen credit:** *Tradução por nebrobeep*.
- **Hardened installer:** validates both segment counts and control-command sequences, protecting events such as the Kafei mailbox / "Ka-ching!" from command displacement.

[Install](#install) · [Buttons](#playstation--xbox-buttons) · [Screenshots](#screenshots) · [FAQ](#faq)

## Contents

- `patch.json` — translations keyed by message ID (same segment count, order and commands as the original).
- `install.py` — cross-platform (Windows/Linux) terminal installer with full validation.
- `tools/` — GMSG codec (`gmsg.py`, `gmsg_text.py`, `mm3d_pack.py`), `validate_patch.py` and `controller_buttons.py`.

## Install

```
python install.py
```

It asks for your original USA `use.gmsg`, applies the patch, validates segments **and** control commands, and can install into an emulator mods folder.

Non-interactive:

```
python install.py --gmsg /path/use.gmsg --out use.ptbr.gmsg --mods /path/load/mods
```

- **DekUI 2.0+:** import the generated `romfs` folder under **General → Fan translation**, enable and restart the game.
- **Citra / Azahar / DekUI 1.x:** `load/mods/0004000000125500/romfs/message/us/use.gmsg`.

## PlayStation / Xbox buttons

The script generates button variants **from your own texture pack** (no game data is distributed) and swaps them in the HUD atlases while preserving filename, hash, dimensions and color mode:

```
python3 tools/controller_buttons.py generate
python3 tools/controller_buttons.py apply --auto     # detect connected controller
python3 tools/controller_buttons.py watch            # hotplug auto-switch
python3 tools/controller_buttons.py apply --ps       # force PlayStation
python3 tools/controller_buttons.py apply --xbox     # force Xbox
python3 tools/controller_buttons.py apply --default  # restore original
```

Requires Pillow (`pip install pillow`).

## Screenshots

| Image | Shows |
|---|---|
| ![Dialogue](docs/screenshots/dialogo.webp) | Translated dialogue with color highlight and HUD prompt |
| ![NPC dialogue](docs/screenshots/dialogo-npc.webp) | Character conversation and proper names |
| ![Menu](docs/screenshots/menu.webp) | In-game instructions and interface |
| ![Scene](docs/screenshots/cena.webp) | Scene in Termina with translated HUD |

## Compatibility

- **Game:** The Legend of Zelda: Majora's Mask 3D — **USA** (`use.gmsg`, 6,152 messages).
- **Emulators:** DekUI 2.0.0+ (`General → Fan translation`); Citra, Azahar, DekUI 1.x (LayeredFS).
- **Systems:** Linux and Windows — Python 3.8+.
- **Validate:** `python3 tools/validate_patch.py patch.json /path/to/use.gmsg` → `ok=6049 divergentes=0 ausentes=0`.

## FAQ

**Installer reports mismatches / altered commands** — you are not using the original USA `use.gmsg` (PAL, JP or already modified). Extract a clean copy from your own game.

**DekUI 2.0 ignores a GMSG in `mods`** — DekUI 2.0+ requires its importer (`General → Fan translation`). The LayeredFS path is for Citra/Azahar/DekUI 1.x.

**DekUI's own messages (e.g. Classic Saving) remain in English** — they belong to the emulator, not the game.

**I edited a texture and the game ignores it** — DekUI/Citra matches PNGs by a **64-bit hash in the filename**: `tex1_WIDTHxHEIGHT_HASH_FORMAT_mip0.png`. Keep the exact filename, dimensions (power of two), mode/alpha and folder (`user/load/textures/0004000000125500/`), with *Use Custom Textures* enabled. Use `tools/controller_buttons.py` to avoid mistakes.

**Game freezes after mailing Kafei's letter / "Ka-ching!"** — this was caused by displaced control commands in a fork's generated GMSG. Here the command sequence is identical to the original and the installer rejects any divergence.

**How to report a bug** — open an issue with game/emulator versions, OS, message ID (if known) and a screenshot.

## Credits & legal

- **Base, tools and validation:** [nebrobeep](https://github.com/nebrobeep/majoras-mask-3d-ptbr), with terminology reference to *Majora's Mask Recompiled em PtBr* by EduardoA (no text reused).
- **Naturalness revision and official glossary (v0.2.0):** [@Zambesu](https://github.com/Zambesu), for [*Edição Amanhecer*](https://github.com/Zambesu/majoras-mask-3d-ptbr), a fork of this project whose naturalness and terminology improvements were partially incorporated into this release.
- **HD textures:** *MM 3D 4K 3.0b* by Henriko (separate pack, not included here).
- *The Legend of Zelda: Majora's Mask 3D* and its characters: Nintendo.

Fan project, free, unaffiliated with Nintendo. This repository does not distribute the ROM or complete game data — only the patch, applied to files you already own. Tools and installer under MIT; see `LICENSE`.
