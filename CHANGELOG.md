# Changelog

## v0.2.0 (2026-12-29)
- **Tradução natural e glossário oficial:** integradas as melhorias semânticas da *Edição Amanhecer* (@Zambesu) — 3.335 mensagens aprimoradas (Rúpia, Fragmento de Coração, Cidade do Relógio, trocadilhos e voz dos personagens), com crédito explícito. Mantidos os 4 ajustes de destaque de cor deste projeto.
- **Proteção contra travamentos em eventos:** instalador e validador agora conferem também a **sequência de comandos de controle** (idêntica ao original), blindando o correio do Kafei / "Ka-ching!" contra deslocamentos de comando.
- **Símbolos de botões PS / Xbox por controle conectado:** `tools/controller_buttons.py` gera variantes a partir do pack do usuário e troca automaticamente (Linux/Windows), sem renomear arquivos nem distribuir dados do jogo.
- **Crédito na tela de título:** *Tradução por nebrobeep* (via textura de crédito, preservando o crédito do pack HD).
- **Apresentação:** README reformulado com capa, tabela legendada de capturas, glossário, FAQ e compatibilidade; capturas otimizadas em WebP.
- Validação: 6.049 mensagens, `0 divergentes`, `0 ausentes`, `0 comandos alterados`, codec 6152/6152.

## v0.1.3 (2026-12-29)
- Corrigidas 4 mensagens (7170, 9081, 13132, 20809) com contagem de segmentos divergente do original, que eram ignoradas silenciosamente pelo instalador.
- `install.py` passa a abortar com aviso detalhado quando o `use.gmsg` não corresponde ao patch.
- README PT/EN: FAQ, compatibilidade, validação e guia de custom textures.
- Capturas convertidas para WebP (10 MB → ~436 KB) e `SHA256SUMS.txt` nas releases.

## v0.1.2 (2026-12-15)
- Revisão semântica em 4 faixas (800 mensagens), 69 correções de naturalidade, concordância, destaques e linhas longas.

## v0.1.1 (2026-12-15)
- Terminologia Rúpia/Rúpias (238 mensagens), correção do diálogo do Vendedor de Máscaras (8100–8108) e auditoria de transbordo/destaques (26 correções).

## v0.1.0 (2026-12-15)
- Primeira release pública do patch PT-BR para Majora's Mask 3D (USA).
- 6.050 mensagens traduzidas; codec GMSG cobrindo 100% das mensagens (round-trip byte-exato).
- Instalador multiplataforma (`install.py`) e ferramentas de aplicação.
