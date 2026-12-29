> English version: [README.en.md](README.en.md)

# 🇧🇷 Tradução PT-BR — The Legend of Zelda: Majora's Mask 3D

![Idioma](https://img.shields.io/badge/idioma-PT--BR-2e7d32)
![Jogo](https://img.shields.io/badge/jogo-3DS%20USA-b71c1c)
![Versão](https://img.shields.io/badge/vers%C3%A3o-v0.2.0-6a1b9a)
![Python](https://img.shields.io/badge/python-3.8%2B-3776ab)
![Licença](https://img.shields.io/badge/ferramentas-MIT-6a1b9a)

Patch de tradução para a versão **USA** de Majora's Mask 3D, aplicável sobre os seus próprios arquivos — sem distribuir ROM nem dados do jogo. Feito para **DekUI 2.0+** (e compatível com Azahar/Citra via LayeredFS).

![Tela de título com crédito da tradução](docs/screenshots/dialogo.webp)

## ✨ O que esta versão entrega

- **6.049 mensagens traduzidas** (98,3% do arquivo; o restante são nomes próprios/placeholders), com validação **0 divergências e 0 comandos alterados** sobre o `use.gmsg` original.
- **Glossário dos Zeldas oficiais em PT-BR**: Rúpia, Fragmento de Coração, Recipiente de Coração, Cidade do Relógio, Torre do Relógio, Pousada Caldeirão, Bolsa de Bombas… Diálogos naturais, trocadilhos adaptados e a voz de cada personagem preservada (a partir da revisão da *Edição Amanhecer*, de @Zambesu, integrada a este projeto com crédito).
- **Símbolos de botões PlayStation (✖ ● □ △) ou Xbox (A B X Y) conforme o controle conectado**, via `tools/controller_buttons.py`.
- **Crédito na tela de título**: *Tradução por nebrobeep*.
- **Instalador multiplataforma** (Windows/Linux) com validação rigorosa, que aborta se o `use.gmsg` não corresponder ou se algum comando de controle divergir (proteção contra travamentos em eventos como o correio do Kafei / "Ka-ching!").

[Instalar](#-instalação) · [Botões por controle](#-botões-ps--xbox) · [Capturas](#-capturas) · [Glossário](#-glossário) · [FAQ](#-perguntas-frequentes-e-erros-comuns)

## 📦 Conteúdo

| Arquivo | Função |
|---|---|
| `patch.json` | Traduções por ID de mensagem (mesma contagem e ordem dos segmentos e comandos do original) |
| `install.py` | Instalador terminal (Windows/Linux) com validação completa |
| `tools/mm3d_pack.py`, `gmsg.py`, `gmsg_text.py` | Codec GMSG e aplicador do patch |
| `tools/validate_patch.py` | Valida um `patch.json` contra o `use.gmsg` do usuário |
| `tools/controller_buttons.py` | Gera e aplica variantes de botões PS/Xbox conforme o controle conectado |

## 🚀 Instalação

**Via instalador (recomendado):**

```
python install.py
```

Ele pede o caminho do seu `use.gmsg` original (versão USA), aplica o patch, valida segmentos **e** comandos de controle, e pode instalar direto na pasta de mods.

Sem perguntas:

```
python install.py --gmsg /caminho/use.gmsg --out use.ptbr.gmsg --mods /caminho/load/mods
```

**No DekUI 2.0+:** importe a pasta `romfs` gerada em **General → Fan translation**, ative e reinicie o jogo. O DekUI 2.0 rejeita GMSG solto na pasta `mods`.
**Citra / Azahar / DekUI 1.x:** copie para `load/mods/0004000000125500/romfs/message/us/use.gmsg`.

## 🎮 Botões PS / Xbox

O script gera as variantes **a partir do seu próprio pacote de texturas** (nada do jogo é distribuído) e troca os símbolos nos atlas do HUD mantendo nome, hash, dimensões e modo:

```
python3 tools/controller_buttons.py generate        # cria variantes PS e Xbox
python3 tools/controller_buttons.py apply --auto    # detecta o controle conectado
python3 tools/controller_buttons.py watch           # troca automaticamente ao conectar/desconectar
python3 tools/controller_buttons.py apply --ps      # força PlayStation
python3 tools/controller_buttons.py apply --xbox    # força Xbox
python3 tools/controller_buttons.py apply --default # restaura o padrão
```

No Linux detecta DualSense/DualShock vs Xbox por `/proc/bus/input/devices`; no Windows usa XInput. Requer Pillow (`pip install pillow`).

## 🖼️ Capturas

| Captura | O que mostra |
|---|---|
| ![Diálogo no jogo](docs/screenshots/dialogo.webp) | Diálogo traduzido com destaque de cor e indicação de avanço no HUD |
| ![Diálogo com NPC](docs/screenshots/dialogo-npc.webp) | Conversa com personagem: naturalidade e nomes próprios preservados |
| ![Menu / instruções](docs/screenshots/menu.webp) | Interface e orientações em português |
| ![Cena do jogo](docs/screenshots/cena.webp) | Cena em Termina com textos e HUD integrados |

Todas em `docs/screenshots/` (WebP otimizado). A imagem de capa do README é a primeira.

## 📖 Glossário (amostra)

| Original | PT-BR |
|---|---|
| Rupee / Rupees | Rúpia / Rúpias |
| Heart Piece / Heart Container | Fragmento de Coração / Recipiente de Coração |
| Clock Town / North Clock Town | Cidade do Relógio / Norte da Cidade do Relógio |
| Clock Tower / Stock Pot Inn | Torre do Relógio / Pousada Caldeirão |
| Bomb Bag / Big Bomb Bag | Bolsa de Bombas / Bolsa de Bombas Grande |
| Song of Time | Canção do Tempo |
| Great Fairy | Grande Fada |

Nomes de personagens e lugares sem adaptação oficial (Link, Zelda, Skull Kid, Kafei, Anju, Termina, Romani…) são mantidos.

## ✅ Compatibilidade e versões testadas

- **Jogo:** The Legend of Zelda: Majora's Mask 3D — **USA** (`use.gmsg` com 6.152 mensagens).
- **Emuladores:** DekUI 2.0.0+ (importador *Fan translation*); Citra, Azahar e DekUI 1.x (LayeredFS).
- **Sistemas:** Linux e Windows — Python 3.8+.
- **Validação:** `python3 tools/validate_patch.py patch.json /seu/use.gmsg` → `ok=6049 divergentes=0 ausentes=0`.

## ❓ Perguntas frequentes e erros comuns

**O instalador informa "divergências" / "comandos alterados"**
Você não está usando o `use.gmsg` original da versão USA (pode ser PAL, JP ou modificado). Extraia o arquivo limpo da sua própria cópia do jogo.

**No DekUI 2.0 o GMSG na pasta `mods` não carrega**
Use **General → Fan translation** → importe a pasta `romfs`, ative e reinicie. O caminho `load/mods/...` é para Citra/Azahar/DekUI 1.x.

**Mensagens do DekUI (ex.: Classic Saving) continuam em inglês**
Pertencem ao emulador, não ao jogo, e não fazem parte deste patch.

**Editei uma textura e o jogo não reconheceu**
No DekUI/Citra, cada PNG é casado por **hash de 64 bits no nome**: `tex1_LARGxALT_HASH_FORMAT_mip0.png`. Mantenha **exatamente o mesmo nome/hash**, mesmas dimensões (potência de 2), mesmo modo/alfa, coloque em `user/load/textures/0004000000125500/` e deixe **Use Custom Textures** ativado. Use `tools/controller_buttons.py` para não errar isso.

**O jogo trava ao depositar a carta do Kafei / "Ka-ching!"**
Esse sintoma ocorreu quando um fork reposicionou comandos de controle dentro do GMSG. Nesta versão a sequência de comandos é **idêntica ao original** e o instalador bloqueia qualquer divergência. Se ainda ocorrer, abra uma issue com o ID da mensagem e captura.

**Ainda aparecem texturas em japonês, alemão ou inglês**
O patch cobre o **texto do jogo** (`use.gmsg`); pacotes HD de terceiros podem ter idiomas mistos. Desative *Use Custom Textures* para testar sem eles.

**Como relatar um erro**
Abra uma issue com versão do jogo e do emulador, sistema, ID da mensagem (se souber) e captura. Para sugestões, use o modelo *Sugestão de tradução*.

## 🙏 Créditos

- **Base, ferramentas e validação:** [nebrobeep](https://github.com/nebrobeep/majoras-mask-3d-ptbr), com referência de terminologia ao pack *Majora's Mask Recompiled em PtBr*, de EduardoA (sem reutilização do texto).
- **Revisão semântica, naturalidade e glossário oficial (v0.2.0):** [@Zambesu](https://github.com/Zambesu) / *Edição Amanhecer*, integrados de volta ao projeto original com autorização e crédito.
- **Texturas HD:** pack *MM 3D 4K 3.0b* de Henriko (distribuído separadamente, não incluído aqui).
- *The Legend of Zelda: Majora's Mask 3D* e personagens: Nintendo.

## ⚖️ Aviso e licença

Projeto de fã, gratuito, sem vínculo com a Nintendo. Este repositório **não distribui a ROM nem os dados completos do jogo**: apenas o patch, aplicável aos arquivos que você já possui. Ferramentas e instalador sob MIT; veja `LICENSE`.
