# Playtest 7: Uptime Advanced até ao fim

Este documento é para a sessão do Claude que vai jogar. Lê-o todo antes de começar.

## Objetivo

Joga o **Uptime Advanced** (HARDCORE + REALISTIC) num **mundo novo**, em survival honesto, até ao objetivo final: a quest **Cinco Noves a Sério** (`forever` no `quests.py`). É o Mainframe Exascale online, com 3 contratos Enterprise, durante 20 minutos seguidos sem falhas. Se não chegares ao fim, vai o mais longe que conseguires.

Ninguém jogou este pack do início ao fim. O mais importante é encontrar **bloqueios**: receitas impossíveis ou circulares, quests que não se conseguem cumprir, ligações entre mods (Mekanism, Immersive Engineering, Modern Industrialization, Oritech, Extreme Reactors, XNet, CC: Tweaked) que não funcionam, e problemas de equilíbrio do modo HARDCORE (clientes saem à 2.ª falha, discos corrompem, racks queimam).

Segue a ordem do Roteiro do pack: Vapor e Aço → Energia → Garagem → Fábrica de Chips → Startup → Indústria Pesada → Última Fronteira (`STAGES["uptime-advanced"]` no `quests.py`).

## Ler primeiro

- `playtests/playtest-6-uptime-2026-12-20.md`: o último playtest (Uptime simples, até ao fim). Tem as regras, as ferramentas do bot e os problemas já corrigidos.
- `playtests/progress-6.md`: o formato do registo.
- `tools/mcplay/server.js`, texto `BOT_HELP`: todas as ações do bot.
- `quests.py` (e `quests_mods.py`): as quests do Advanced, com `hard=True`.
- `README.md` do pack e `../datacenter/CLAUDE.md` (regras do repositório do mod).

## Como jogar

O MCP mcplay **não está ligado** nesta sessão. Usa as ferramentas de linha de comandos, em `tools/mcplay/`:

- `node tools/mcplay/rcon.js "comando"` corre comandos de consola; `node tools/mcplay/rcon.js -b "ação" "ação"...` corre ações do bot e para na primeira que falha.
- `act.js`, `gather.js`, `dig.js`, `smelt.js`, `store.js`, `build.js`, `rackserver.js`, `mine.sh`, `assemble.sh`: veja-se o cabeçalho de cada uma.
- O RCON só aguenta um comando de cada vez.

**Servidor:** a API pública da CurseForge (`api.curse.tools`) está a recusar pedidos (403), e o `play_server.sh` precisa dela. Usa a variante que copia os mods do teste de arranque:

```
export JAVA_HOME="C:/Program Files/Android/openjdk/jdk-21.0.8"
bash C:/Users/BrunoPacheco/AppData/Local/Temp/claude/s/299860102411/scratchpad/play_offline.sh uptime-advanced --fresh   # em segundo plano
```

Usa `--fresh` só no primeiro arranque. Quando a API voltar, podes usar `./play_server.sh uptime-advanced`. O servidor corre o mod a partir do código em `../datacenter`, com RCON na porta 25575 (senha `dcbot`) e jogo na porta 25598. O log fica em `test/uptime-advanced-play/boot.log`. Para parar: `node tools/mcplay/rcon.js stop`.

## Regras do jogo

- Survival honesto: o bot faz o que um jogador faria. Comandos de consola servem só para inspecionar ou para coisas que a ferramenta não consegue fazer. Regista cada exceção no relatório.
- **Mobs:** o FakePlayer não faz aparecer mobs naturais. Quando um mob é necessário, podes usar `/summon` (regra dos playtests anteriores) e contas no relatório quantos foram.
- Pedidos de autocrafting e ecrãs sem ação no bot podem ir por `/datacenter craft` e semelhantes; declara-os no relatório.
- Se o bot ou uma ferramenta impedir algo que um jogador faria, corrige a ferramenta (como no playtest 6).

## Não mexer (muito importante)

Está a correr ao mesmo tempo um **servidor para amigos**: `test/uptime-host`, a partir de `../datacenter-host`, na porta 25565, com o `playit.exe` em `C:/gitgaming/tools-playit`.

- **Nunca corras `test_boot.sh`**: mata todos os processos java com "datacenter" na linha de comandos, incluindo o dos amigos.
- Não pares nem mates processos java a não ser o do teu servidor (pelo PID ou com o `stop` por RCON). Não mexas em `test/uptime-host`, `../datacenter-host` nem no playit.

## Correções

- Bugs do mod: corrige em `../datacenter` (Java). Segue o `../datacenter/CLAUDE.md`: wiki em pt e en, `CHANGELOG.md` (secção nova "0.10.2 (em curso)"), textos em en_us, pt_br e pt_pt, e assets pelo `tools/generate_assets.py`. Para o servidor apanhar a correção, faz `stop` e arranca outra vez (sem `--fresh`).
- Bugs do pack: muda o `quests.py`, o `quests_mods.py` ou o KubeJS em `packs/uptime-advanced/overrides`, nunca os SNBT gerados.
- Faz commits locais com o email noreply do GitHub (já está no git config). Cada mensagem acaba com:
  ```
  Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
  Claude-Session: https://claude.ai/code/session_01UsiR8xrdXnSNUC1WNBHKtW
  ```
  **Não faças push**, nem releases, nem uploads para a CurseForge.
- As capturas de ecrã, se houver, são sempre com o jogo em inglês.

## Registo e relatório

- Vai acrescentando linhas a `playtests/progress-7.md`, no formato `HH:MM texto`, em português e curtas. Escreve uma linha em cada marco, em cada bug encontrado ou corrigido, e pelo menos uma a cada 15 minutos. O utilizador acompanha este ficheiro ao vivo.
- No fim, escreve `playtests/playtest-7-uptime-advanced-2026-12-23.md` no formato do playtest 6: resumo e tabela de etapas, problemas do mod e do pack com as correções, ferramentas, summons e exceções, dicas acrescentadas às quests, notas de equilíbrio e comparação com o Uptime simples.
- Para o servidor no fim e acaba com um resumo curto: até onde chegaste, o que corrigiste (com os commits) e o que ficou por resolver.
