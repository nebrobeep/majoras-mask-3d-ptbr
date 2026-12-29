#!/usr/bin/env python3
"""Instalador da tradução PT-BR para Majora's Mask 3D (Windows e Linux).

Aplica patch.json sobre o seu próprio use.gmsg e, opcionalmente, instala o
resultado numa pasta de mods (LayeredFS) de um emulador compatível.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'tools'))
import gmsg_text  # noqa: E402
import mm3d_pack  # noqa: E402

TITLE_ID = '0004000000125500'
BANNER = """
==================================================
  Tradução PT-BR  -  Majora's Mask 3D (USA)
=================================================="""


def ask_path(prompt: str) -> Path:
    while True:
        raw = input(prompt).strip().strip('"\'')
        if not raw:
            print('  caminho vazio, tente novamente.')
            continue
        path = Path(raw).expanduser()
        if not path.exists():
            print(f'  não encontrado: {path}')
            continue
        return path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--gmsg', help='use.gmsg original do jogo')
    parser.add_argument('--out', help='arquivo de saída')
    parser.add_argument('--mods', help='pasta load/mods do emulador para instalar')
    parser.add_argument('--yes', action='store_true', help='não fazer perguntas')
    args = parser.parse_args()

    print(BANNER)
    patch = json.loads((ROOT / 'patch.json').read_text(encoding='utf-8'))
    messages = {int(k): v for k, v in patch['messages'].items()}
    print(f'Patch: {len(messages)} mensagens ({patch.get("game", "MM3D")})')

    gmsg = Path(args.gmsg) if args.gmsg else ask_path('Caminho do use.gmsg do seu jogo: ')
    out = Path(args.out) if args.out else gmsg.with_name('use.ptbr.gmsg')

    file = mm3d_pack.GmsgFile.load(gmsg)
    valid = {}
    problems = []
    for message_id, segments in messages.items():
        entry = file.message(message_id)
        if entry is None:
            problems.append(f'  ID {message_id}: ausente no seu use.gmsg')
            continue
        try:
            count = sum(1 for token in gmsg_text.decode(entry.payload) if token.kind == 'text')
        except Exception as exc:
            problems.append(f'  ID {message_id}: não foi possível decodificar ({exc})')
            continue
        if len(segments) == count:
            valid[message_id] = segments
        else:
            problems.append(
                f'  ID {message_id}: esperados {count} segmentos, patch tem {len(segments)}'
            )

    if problems:
        print('ERRO: seu use.gmsg não corresponde a este patch '
              '(use a versão USA original do jogo).')
        print('\n'.join(problems[:20]))
        if len(problems) > 20:
            print(f'  ... e mais {len(problems) - 20} divergências')
        return 1

    changed = file.translate(valid)
    result = file.save(out)

    # Proteção contra o bug dos comandos deslocados (ex.: "Ka-ching!" do correio):
    # a sequência de comandos de cada mensagem deve ser idêntica à do original.
    original = mm3d_pack.GmsgFile.load(gmsg)
    cmds_bad = []
    for message_id in changed:
        before = [t.value for t in gmsg_text.decode(
            original.message(message_id).payload) if t.kind == 'cmd']
        after = [t.value for t in gmsg_text.decode(
            file.message(message_id).payload) if t.kind == 'cmd']
        if before != after:
            cmds_bad.append(message_id)
    if cmds_bad:
        print(f'ERRO: comandos de controle alterados em {len(cmds_bad)} mensagens: {cmds_bad[:10]}')
        return 1
    print(f'OK: {len(changed)} mensagens traduzidas -> {out}')
    print(f'   ({result["messages"]} mensagens validadas no arquivo)')

    mods = Path(args.mods) if args.mods else None
    if mods is None and not args.yes:
        raw = input('Instalar numa pasta de mods do emulador? (Enter para não): ').strip()
        if raw:
            mods = Path(raw).expanduser()
    if mods:
        destination = mods / TITLE_ID / 'romfs/message/us'
        destination.mkdir(parents=True, exist_ok=True)
        shutil.copy2(out, destination / 'use.gmsg')
        print(f'Instalado em: {destination}')
        print('Ative o mod (LayeredFS) do título MM3D no emulador.')
    print('\nPronto!')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
