# 🇧🇷 Majora's Mask 3D — Tradução PT-BR

Patch de tradução para **The Legend of Zelda: Majora's Mask 3D (USA)**. Aplique-o aos arquivos extraídos da sua própria cópia do jogo. **Este projeto não inclui ROM nem arquivos do jogo.**

[⬇️ Baixar](https://github.com/nebrobeep/majoras-mask-3d-ptbr/releases/latest) · [Instalar](#-instalação-passo-a-passo) · [Capturas](#-veja-no-jogo) · [FAQ](#-dúvidas-frequentes) · [English](README.en.md)

![Diálogo de Majora's Mask 3D com a tradução PT-BR](docs/screenshots/dialogo.webp)

| Idioma | Jogo | Versão | Emuladores |
|---|---|---|---|
| Português do Brasil | Majora's Mask 3D — USA | v0.2.0 | DekUI 2.0+, Azahar, Citra |

## ✨ O que você vai encontrar

- **6.049 mensagens traduzidas**, com diálogos naturais, trocadilhos adaptados e personagens com sua própria voz.
- **Terminologia familiar aos jogos Zelda oficiais em PT-BR**, como Rúpia, Fragmento de Coração, Cidade do Relógio e Pousada Caldeirão.
- **Instalador para Windows e Linux** que valida seu arquivo e impede a aplicação de um patch incompatível.
- Opção para exibir botões **PlayStation ou Xbox** conforme o controle conectado (recurso avançado; requer seu próprio pacote de texturas).

## 📥 Instalação passo a passo

### 1. Baixe os arquivos do projeto

Abra **[a página da versão mais recente](https://github.com/nebrobeep/majoras-mask-3d-ptbr/releases/latest)**. Em *Assets*, baixe **Source code (zip)** e extraia o ZIP para uma pasta no computador. Isso inclui o instalador, as ferramentas e o patch.

> Não baixe apenas `patch.json`: ele não é o instalador. O arquivo `patch.json` e as ferramentas também estão disponíveis nesta página do GitHub em **Code → Download ZIP**.

### 2. Separe o arquivo do seu jogo

Você precisa do arquivo original **`use.gmsg` da versão USA**, extraído da sua própria cópia do jogo. O patch não inclui esse arquivo. Se ainda não o extraiu, consulte o guia do emulador ou da ferramenta que você usa para extrair arquivos do seu jogo.

### 3. Execute o instalador

É necessário ter **Python 3.8 ou superior** instalado. Abra um terminal na pasta que você extraiu e execute:

**Windows**

```powershell
py install.py
```

**Linux**

```bash
python3 install.py
```

Quando solicitado, informe o caminho do seu `use.gmsg`. O instalador cria `use.ptbr.gmsg` ao lado do arquivo original. Ele valida a compatibilidade antes de aplicar a tradução; se o arquivo não corresponder à versão USA esperada, interrompe a instalação sem aplicar o patch.

### 4. Coloque a tradução no emulador

**DekUI 2.0 ou superior**

Rode o instalador apontando `--mods` para uma pasta temporária que você possa encontrar facilmente:

```powershell
py install.py --gmsg "C:\caminho\use.gmsg" --mods "C:\MM3D-PTBR"
```

No Linux:

```bash
python3 install.py --gmsg "/caminho/use.gmsg" --mods "/caminho/MM3D-PTBR"
```

No DekUI, importe a pasta `romfs` criada dentro de `MM3D-PTBR/0004000000125500/romfs` em **General → Fan translation**, ative a tradução e reinicie o jogo. O DekUI 2.0+ usa esse importador; não coloque o arquivo GMSG solto na pasta `mods`.

**Azahar, Citra ou DekUI 1.x**

Passe ao instalador a pasta `load/mods` do emulador. Ele criará a estrutura necessária:

```bash
python3 install.py --gmsg "/caminho/use.gmsg" --mods "/caminho/para/load/mods"
```

No Windows, use `py` no lugar de `python3`. Depois, ative o mod/LayeredFS de Majora's Mask 3D no emulador. O arquivo será instalado em `load/mods/0004000000125500/romfs/message/us/use.gmsg`.

## 🖼️ Veja no jogo

| Diálogo | Conversa com NPC |
|---|---|
| ![Diálogo traduzido](docs/screenshots/dialogo.webp) | ![Conversa com NPC](docs/screenshots/dialogo-npc.webp) |

| Menu e instruções | Cena em Termina |
|---|---|
| ![Menu traduzido](docs/screenshots/menu.webp) | ![Cena em Termina](docs/screenshots/cena.webp) |

## 📖 Exemplos de terminologia

| Original | Tradução |
|---|---|
| Rupee / Rupees | Rúpia / Rúpias |
| Heart Piece / Heart Container | Fragmento de Coração / Recipiente de Coração |
| Clock Town / Clock Tower | Cidade do Relógio / Torre do Relógio |
| Stock Pot Inn | Pousada Caldeirão |
| Song of Time / Great Fairy | Canção do Tempo / Grande Fada |

Nomes sem adaptação oficial, como Link, Zelda, Skull Kid, Kafei, Anju e Termina, são mantidos.

## 🎮 Símbolos de botões PlayStation / Xbox

O script `tools/controller_buttons.py` pode gerar e aplicar variantes de botões às texturas do HUD **a partir do seu próprio pacote de texturas**. Não é necessário para instalar a tradução. Requer Pillow (`pip install pillow`).

```bash
python3 tools/controller_buttons.py generate
python3 tools/controller_buttons.py apply --auto
```

No Windows, use `py` no lugar de `python3`. Consulte `python3 tools/controller_buttons.py --help` para outras opções.

## ❓ Dúvidas frequentes

**Preciso de uma ROM ou o projeto inclui o jogo?**

Não. Você precisa ter sua própria cópia do jogo e extrair dela o `use.gmsg`. O repositório contém apenas o patch e as ferramentas.

**O patch funciona com qualquer versão do jogo?**

Ele foi preparado para a versão **USA**. Versões de outras regiões ou arquivos modificados podem não ser compatíveis; o instalador verifica isso e interrompe a aplicação se encontrar divergências.

**O instalador encontrou divergências ou comandos alterados. O que faço?**

Confira se selecionou o `use.gmsg` original da versão USA. Não use um arquivo já traduzido, modificado ou de outra região.

**O jogo continua mostrando mensagens do DekUI em inglês.**

Mensagens próprias do emulador (por exemplo, “Classic Saving”) não fazem parte do jogo e não são traduzidas pelo patch.

**Algumas texturas ainda aparecem em outro idioma.**

O patch traduz o texto do jogo, não as texturas de pacotes HD de terceiros. Desative *Use Custom Textures* para verificar.

**O jogo travou ao enviar a carta do Kafei / “Ka-ching!”**

O instalador valida que os comandos de controle permaneçam na sequência original. Se o problema persistir, abra uma [issue](https://github.com/nebrobeep/majoras-mask-3d-ptbr/issues/new/choose) com seu emulador, sistema e uma captura.

**Como reporto um erro ou sugiro uma tradução?**

Use [Relatar um problema](https://github.com/nebrobeep/majoras-mask-3d-ptbr/issues/new?template=bug.md) ou [Sugerir uma tradução](https://github.com/nebrobeep/majoras-mask-3d-ptbr/issues/new?template=sugestao.md). Inclua o emulador, o sistema, o contexto e uma captura, se possível.

## 🙏 Créditos

- **Projeto, ferramentas e validação:** [nebrobeep](https://github.com/nebrobeep/majoras-mask-3d-ptbr).
- **Naturalização e glossário oficial (v0.2.0):** [@Zambesu](https://github.com/Zambesu), pela [*Edição Amanhecer*](https://github.com/Zambesu/majoras-mask-3d-ptbr), fork deste projeto cujas melhorias de naturalidade e terminologia foram parcialmente incorporadas a este release.
- **Texturas HD:** pack *MM 3D 4K 3.0b* de Henriko (distribuído separadamente, não incluído aqui).
- *The Legend of Zelda: Majora's Mask 3D* e seus personagens: Nintendo.

## ⚖️ Aviso e licença

Projeto de fã, gratuito e sem vínculo com a Nintendo. Este repositório não distribui ROM nem dados completos do jogo. Ferramentas e instalador estão sob a licença MIT; veja [`LICENSE`](LICENSE).
