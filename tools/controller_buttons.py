#!/usr/bin/env python3
"""Símbolos de botões PS / Xbox conforme o controle conectado (MM3D / DekUI).

O DekUI/Citra casa custom textures pelo hash de 64 bits no nome do arquivo:
    tex1_LARGxALT_HASH_FORMAT_mip0.png
Por isso este script NUNCA renomeia arquivos nem muda dimensões/modo: ele só
redesenha os quatro círculos A/B/X/Y dentro do atlas de HUD, preservando todo
o resto da imagem byte a byte, e guarda as variantes em pastas separadas.

Uso:
    python3 tools/controller_buttons.py generate
    python3 tools/controller_buttons.py apply --auto        # detecta o controle
    python3 tools/controller_buttons.py apply --ps          # força PlayStation
    python3 tools/controller_buttons.py apply --xbox        # força Xbox
    python3 tools/controller_buttons.py apply --default     # restaura o original
    python3 tools/controller_buttons.py watch               # troca ao conectar/desconectar

Nenhum arquivo do jogo é distribuído: as variantes são geradas a partir do seu
próprio pacote de texturas.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
import time
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    raise SystemExit('Requer Pillow: python3 -m pip install pillow')

DEKUI_DEFAULT = Path.home() / 'MyGames/Dekui-2.0.0-Linux-x86_64'
STORAGE = Path.home() / '.local/share/mm3d-ptbr-buttons'
TITLE_ID = '0004000000125500'
# Posições dos 4 círculos A/B/X/Y no atlas 2048x1024 (escala linear para outras resoluções)
BASE_SIZE = (2048, 1024)
BASE_CIRCLES = [(956, 57), (1084, 57), (1212, 57), (1339, 57)]
BASE_RADIUS = 47

XBOX = {
    'A': ((29, 185, 84), 'A'),
    'B': ((232, 17, 35), 'B'),
    'X': ((0, 120, 215), 'X'),
    'Y': ((242, 185, 5), 'Y'),
}
# No DualSense: A = ✖, B = ●, X = □, Y = △ (conforme mapeamento SDL do DekUI)
PS = {
    'A': ('cross', (0, 112, 221)),
    'B': ('circle', (230, 45, 75)),
    'X': ('square', (224, 82, 138)),
    'Y': ('triangle', (50, 190, 110)),
}


def texture_root(dekui: Path) -> Path:
    return dekui / 'user/load/textures' / TITLE_ID


def find_atlases(root: Path) -> list[Path]:
    """Encontra atlas de HUD em UI/ que contenham os 4 círculos A/B/X/Y."""
    hits = []
    for p in sorted((root / 'UI').rglob('tex1_256x128_*.png')):
        im = Image.open(p).convert('RGBA')
        w, h = im.size
        if w < 512 or h < 256:
            continue
        sx, sy = w / BASE_SIZE[0], h / BASE_SIZE[1]
        ok = True
        for cx, cy in BASE_CIRCLES:
            x, y = int(cx * sx), int(cy * sy)
            r = max(3, int(BASE_RADIUS * min(sx, sy) * 0.65))
            rim = im.getpixel((x - r, y))       # borda do círculo (clara)
            k = max(2, r // 3)
            box = im.crop((x - k, y - k, x + k, y + k)).convert('RGB')
            pix = list(box.getdata())
            dark = sum(1 for c in pix if sum(c) / 3 < 90) / len(pix)
            if min(rim[:3]) < 100 or dark < 0.25:
                ok = False
                break
        if ok:
            hits.append(p)
    return hits


def font(size: int):
    for path in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
                 '/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf'):
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_xbox(im: Image.Image, cx: int, cy: int, radius: int, letter: str, rgb) -> None:
    d = ImageDraw.Draw(im)
    d.ellipse((cx - radius, cy - radius, cx + radius, cy + radius),
              fill=rgb + (255,), outline=(20, 20, 24, 255), width=max(2, radius // 14))
    f = font(max(10, int(radius * 1.25)))
    box = d.textbbox((0, 0), letter, font=f)
    d.text((cx - (box[2] - box[0]) / 2, cy - (box[3] - box[1]) / 2 - box[1] * 0.05),
           letter, font=f, fill=(255, 255, 255, 255))


def draw_ps(im: Image.Image, cx: int, cy: int, radius: int, symbol: str, rgb) -> None:
    d = ImageDraw.Draw(im)
    d.ellipse((cx - radius, cy - radius, cx + radius, cy + radius),
              fill=(232, 232, 236, 255), outline=(60, 60, 68, 255),
              width=max(2, radius // 16))
    s = int(radius * 0.58)
    w = max(3, s // 6)
    col = rgb + (255,)
    if symbol == 'cross':
        d.line((cx - s, cy - s, cx + s, cy + s), fill=col, width=w)
        d.line((cx - s, cy + s, cx + s, cy - s), fill=col, width=w)
    elif symbol == 'circle':
        d.ellipse((cx - s, cy - s, cx + s, cy + s), outline=col, width=w)
    elif symbol == 'square':
        d.rectangle((cx - s, cy - s, cx + s, cy + s), outline=col, width=w)
    elif symbol == 'triangle':
        d.polygon([(cx, cy - s), (cx - s, cy + s), (cx + s, cy + s)], outline=col, width=w)


def make_variant(src: Path, dest: Path, style: str) -> None:
    im = Image.open(src).convert('RGBA')
    w, h = im.size
    sx, sy = w / BASE_SIZE[0], h / BASE_SIZE[1]
    radius = max(6, int(BASE_RADIUS * min(sx, sy)))
    for idx, (cx, cy) in enumerate(BASE_CIRCLES):
        x, y = int(cx * sx), int(cy * sy)
        if style == 'xbox':
            rgb, letter = list(XBOX.values())[idx]
            draw_xbox(im, x, y, radius, letter, rgb)
        else:
            symbol, rgb = list(PS.values())[idx]
            draw_ps(im, x, y, radius, symbol, rgb)
    dest.parent.mkdir(parents=True, exist_ok=True)
    im.save(dest)


def generate(dekui: Path) -> int:
    root = texture_root(dekui)
    atlases = find_atlases(root)
    if not atlases:
        print('Nenhum atlas A/B/X/Y encontrado em', root)
        return 0
    for style in ('ps', 'xbox'):
        out = STORAGE / style
        for p in atlases:
            make_variant(p, out / p.relative_to(root), style)
    (STORAGE / 'atlases.json').write_text(
        json.dumps([str(p.relative_to(root)) for p in atlases], ensure_ascii=False, indent=2))
    print(f'Variantes geradas: {len(atlases)} atlas × 2 estilos em {STORAGE}')
    return len(atlases)


def detect_controller() -> str:
    """Detecta PlayStation vs Xbox entre os dispositivos conectados."""
    if sys.platform.startswith('linux'):
        path = Path('/proc/bus/input/devices')
        names = [line for line in path.read_text(errors='ignore').splitlines()
                 if line.startswith('N: Name=')] if path.exists() else []
        joined = ' '.join(names).lower()
        if any(k in joined for k in ('dualsense', 'dualshock', 'playstation', 'ps4', 'ps5', 'sony')):
            return 'ps'
        if any(k in joined for k in ('xbox', 'xinput', 'microsoft controller')):
            return 'xbox'
        return 'default'
    if sys.platform == 'win32':
        import ctypes
        for idx in range(4):
            state = ctypes.create_string_buffer(64)
            if ctypes.windll.xinput1_4.XInputGetState(idx, state) == 0:
                return 'xbox'
        # SDL/Windows: nomes via setupapi seriam necessários para PS; fallback
    return 'default'


def apply(style: str, dekui: Path) -> None:
    root = texture_root(dekui)
    cfg = STORAGE / 'atlases.json'
    if not cfg.exists():
        generate(dekui)
    atlases = json.loads(cfg.read_text()) if cfg.exists() else []
    backup = STORAGE / 'original'
    for rel in atlases:
        dst = root / rel
        if not dst.exists():
            continue
        orig = backup / rel
        if not orig.exists():
            orig.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(dst, orig)
        if style == 'default' or not (STORAGE / style / rel).exists():
            shutil.copy2(orig, dst)
        else:
            shutil.copy2(STORAGE / style / rel, dst)
    (STORAGE / 'active.json').write_text(json.dumps({'style': style, 'atlases': len(atlases)}))
    label = {'ps': 'PlayStation (✖ ● □ △)', 'xbox': 'Xbox (A B X Y)',
             'default': 'padrão'}.get(style, style)
    print(f'Botões aplicados: {label} ({len(atlases)} atlas)')


def watch(dekui: Path) -> None:
    last = None
    print('Monitorando controles... Ctrl+C para sair.')
    try:
        while True:
            cur = detect_controller()
            if cur != last:
                apply(cur, dekui)
                last = cur
            time.sleep(3)
    except KeyboardInterrupt:
        print('\nEncerrado.')


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('action', choices=['generate', 'apply', 'watch'])
    ap.add_argument('--dekui', type=Path, default=DEKUI_DEFAULT)
    ap.add_argument('--auto', action='store_true')
    ap.add_argument('--ps', action='store_true')
    ap.add_argument('--xbox', action='store_true')
    ap.add_argument('--default', action='store_true')
    args = ap.parse_args()
    if args.action == 'generate':
        generate(args.dekui)
    elif args.action == 'watch':
        watch(args.dekui)
    else:
        style = ('ps' if args.ps else 'xbox' if args.xbox else 'default' if args.default
                 else detect_controller())
        apply(style, args.dekui)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
