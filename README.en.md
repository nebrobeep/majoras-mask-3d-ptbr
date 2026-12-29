# PT-BR Translation - The Legend of Zelda: Majora's Mask 3D (DekUI)

Fan translation patch for the USA version of the game, applied to your own game files.

## Contents
- `patch.json` - translations keyed by message ID (same segment count and order as the original).
- `tools/` - GMSG codec and patcher used to validate/apply.
- `install.py` - cross-platform (Windows/Linux) terminal installer.

## Usage
```
python install.py
```
It asks for your `use.gmsg`, applies the patch, validates the archive and can install it into an emulator mods folder.

Non-interactive:
```
python install.py --gmsg /path/use.gmsg --out use.ptbr.gmsg --mods /path/load/mods
```

## Emulators
- **DekUI 2.0.0+:** official importer (General -> Fan translation).
- **Citra / Azahar / DekUI 1.x:** LayeredFS at `load/mods/0004000000125500/romfs/message/us/use.gmsg`.
- ROM patching also works with 3DS RomFS tools.

## Credits
- PT-BR translation produced in this project, with terminology reference to
  "Majora's Mask Recompiled em PtBr" by EduardoA (no text reused).
- The Legend of Zelda: Majora's Mask 3D and its characters: Nintendo.

## Compatibility and tested versions
- **Game:** The Legend of Zelda: Majora's Mask 3D — **USA version** (`use.gmsg` with 6,152 messages).
- **Emulators:** DekUI 2.0.0+ (official importer `General -> Fan translation`); Citra, Azahar and DekUI 1.x (LayeredFS).
- **Systems:** Linux and Windows — `install.py` requires Python 3.8+.
- **Status:** `patch.json` applied and validated against the original `use.gmsg` (6,049 messages, 0 mismatches).

## FAQ and common errors

**The installer reports "mismatches" / "your use.gmsg does not match"**
You are not using the original USA `use.gmsg` (it may be PAL, JP, or already modified). Extract a clean copy from your own game and retry.

**DekUI 2.0 does not load a GMSG placed in `mods`**
DekUI 2.0+ requires its own importer: `General -> Fan translation` → import the generated `romfs` folder, enable it and restart the game. The `load/mods/0004000000125500/romfs/message/us/use.gmsg` path is for Citra/Azahar/DekUI 1.x.

**DekUI's own messages (e.g. Classic Saving) stay in English**
They belong to the emulator, not the game, and are not part of this patch.

**I edited a texture (e.g. Xbox buttons) and the game ignores it**
In DekUI/Citra, each PNG is matched to the original texture by a **64-bit hash in the filename**: `tex1_WIDTHxHEIGHT_HASH_FORMAT_mip0.png`.
1. **Do not rename the file** — keep the exact same name/hash and replace only the PNG contents.
2. Keep the **same dimensions** (power of two) and the same color mode/alpha.
3. Place it in `user/load/textures/0004000000125500/` (same subfolder as the original) with **Use Custom Textures** enabled.
4. If the pack has a `pack.json`, keep its hash mappings intact.

Button prompts (A/B/X/Y) are not separate files: they live inside an icon atlas (e.g. `UI/tex1_128x64_337888C1F7BB9DF5_4_mip0.png` for USA, or `UI/tex1_128x64_D12214606E36AFB7_4_mip0.png` for DekUI menus). Edit the glyphs inside the atlas while keeping the filename and dimensions.

**Some textures are still in Japanese, German or English**
This project translates the game's **text** (`use.gmsg`); it does not distribute HD texture packs. Third-party packs can mix languages; disable *Use Custom Textures* in DekUI to test without them, or replace the PNGs while keeping their names/hashes.

**Validate before applying**

```
python3 tools/validate_patch.py patch.json /path/to/your/use.gmsg
```

Expected output: `ok=6049 divergentes=0 ausentes=0`.

**Reporting a bug**
Open an issue with the game and emulator versions, your OS, the message ID (if known), and a screenshot. For wording suggestions, use the *Sugestão de tradução* template.

## Screenshots

![Dialogue](docs/screenshots/dialogo.webp)

More in `docs/screenshots/`.

## Legal
This project does not distribute the ROM or the game's complete data. The patch
contains only the translations, applicable to files the user already owns.
See `LICENSE`.
