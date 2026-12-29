> English version: [README.en.md](README.en.md)

# Tradução PT-BR - The Legend of Zelda: Majora's Mask 3D (DekUI)

Patch de tradução para a versão USA do jogo, aplicável sobre os seus próprios arquivos.

## Conteúdo
- `patch.json` - traduções por ID de mensagem (mesma contagem e ordem dos segmentos do original).
- `tools/` - ferramentas usadas para validar e aplicar (mm3d_pack.py, gmsg.py, gmsg_text.py).

## Como aplicar
1. Extraia `message/us/use.gmsg` dos seus próprios arquivos do jogo.
2. Rode:
   ```
   python3 tools/mm3d_pack.py use.gmsg patch_para_aplicar.json use_ptbr.gmsg
   ```
3. Importe no DekUI (General -> Fan translation).

## Créditos
- Tradução PT-BR: produzida neste projeto, com referência de terminologia ao pack
  "Majora's Mask Recompiled em PtBr" de EduardoA (sem reutilização do texto).
- The Legend of Zelda: Majora's Mask 3D e personagens: Nintendo.

## Aviso
Este repositório não distribui a ROM nem os dados completos do jogo. O patch
contém apenas as traduções, aplicáveis aos arquivos que o usuário já possui.

## Instalador (Windows e Linux)

O instalador é em Python (funciona nos dois sistemas), com interface de terminal:

```
python install.py
```

Ele pede o caminho do seu `use.gmsg`, aplica o patch, valida o arquivo e pode
instalar o resultado numa pasta de mods do emulador.

Opções sem perguntas:

```
python install.py --gmsg /caminho/use.gmsg --out use.ptbr.gmsg --mods /caminho/load/mods
```

## Emuladores

- **DekUI 2.0.0+:** use o importador oficial (General -> Fan translation) com o
  pacote gerado; ele rejeita GMSG modificado solto na pasta de mods.
- **Citra / Azahar / DekUI 1.x:** LayeredFS em
  `load/mods/0004000000125500/romfs/message/us/use.gmsg`.
- Também é possível aplicar o patch na ROM (RomFS) com ferramentas de extração 3DS.

## Compatibilidade e versões testadas

- **Jogo:** The Legend of Zelda: Majora's Mask 3D — **versão USA** (`use.gmsg` com 6.152 mensagens).
- **Emuladores:** DekUI 2.0.0+ (importador `General -> Fan translation`); Citra, Azahar e DekUI 1.x (LayeredFS).
- **Sistemas:** Linux e Windows — `install.py` requer Python 3.8+.
- **Estado:** `patch.json` aplicado e validado sobre o `use.gmsg` original (6.049 mensagens, 0 divergências).

## Perguntas frequentes e erros comuns

**O instalador informa "divergências" / "use.gmsg não corresponde"**
Você não está usando o `use.gmsg` original da versão USA (pode ser PAL, JP ou um arquivo já modificado). Extraia o arquivo limpo da sua própria cópia do jogo e tente de novo.

**No DekUI 2.0 o GMSG na pasta `mods` não carrega**
O DekUI 2.0+ usa o importador próprio: `General -> Fan translation` → importe a pasta `romfs` gerada, ative e reinicie o jogo. O caminho `load/mods/0004000000125500/romfs/message/us/use.gmsg` é para Citra/Azahar/DekUI 1.x.

**Mensagens do próprio DekUI (ex.: Classic Saving) continuam em inglês**
Elas pertencem ao emulador, não ao jogo, e não fazem parte deste patch.

**Editei uma textura (por exemplo, para botões de Xbox) e o jogo não reconheceu**
No DekUI/Citra, cada PNG é associado à textura original por um **hash de 64 bits presente no nome do arquivo**: `tex1_LARGxALT_HASH_FORMAT_mip0.png`. Por isso:
1. **Não renomeie o arquivo** — mantenha exatamente o mesmo nome/hash e substitua apenas o conteúdo do PNG.
2. Mantenha as **mesmas dimensões** (potência de 2) e o mesmo modo/alfa do original.
3. Coloque em `user/load/textures/0004000000125500/` (mesma subpasta do original) com **Use Custom Textures** ativado.
4. Se houver `pack.json` na pasta do pack, não remova o mapeamento de hashes dele.

Os botões A/B/X/Y de prompt não são arquivos separados: ficam dentro de um atlas de ícones (por exemplo `UI/tex1_128x64_337888C1F7BB9DF5_4_mip0.png` na USA, ou `UI/tex1_128x64_D12214606E36AFB7_4_mip0.png` nos menus do DekUI). É preciso redesenhar os glifos dentro do atlas mantendo nome/dimensões.

**Ainda aparecem texturas em japonês, alemão ou inglês**
Este projeto corrige o **texto do jogo** (`use.gmsg`), não distribui pacotes de texturas HD. Pacotes de terceiros podem conter idiomas misturados; para testar sem eles, desative *Use Custom Textures* no DekUI ou substitua os PNGs preservando nome/hash.

**Como validar o patch antes de aplicar**

```
python3 tools/validate_patch.py patch.json /caminho/do/seu/use.gmsg
```

Saída esperada: `ok=6049 divergentes=0 ausentes=0`.

**Como relatar um erro**
Abra uma issue com: versão do jogo e do emulador, sistema operacional, ID da mensagem (se souber) e uma captura de tela. Para sugestões de tradução, use o modelo *Sugestão de tradução*.

## Capturas

![Diálogo](docs/screenshots/dialogo.webp)

Mais em `docs/screenshots/` (`.webp`: diálogo, menu, cena e diálogo de NPC).

## Licença

MIT para as ferramentas e o instalador; o texto traduzido é uma tradução de fã
gratuita com créditos. Veja `LICENSE`.
