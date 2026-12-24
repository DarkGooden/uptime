# Uptime e Uptime Advanced

Dois modpacks para **Minecraft 1.21.1 / NeoForge** construídos à volta do [Advanced Datacenter](https://github.com/DarkGooden/datacenter). Instalam-se pela CurseForge: [Uptime](https://www.curseforge.com/minecraft/modpacks/uptime) e [Uptime Advanced](https://www.curseforge.com/minecraft/modpacks/uptime-advanced).

| | **Uptime** | **Uptime Advanced** |
|---|---|---|
| Estilo | Descontraído: constrói bonito, nada se perde | Hardcore: racks que queimam, discos que corrompem, clientes que saem |
| Datacenter | `CASUAL`, receitas `SIMPLE` | `HARDCORE`, receitas `REALISTIC` (cadeia de chips completa), clientes saem à 2.ª falha |
| Energia | Create (+ New Age), Powah (com painéis solares) | Mekanism + Generators, Extreme Reactors, Immersive Engineering |
| Indústria | Create | Mekanism, Immersive Engineering, Modern Industrialization, Oritech |
| Logística | Pipez | XNet |
| Integração (KubeJS) | Racks com chapas de ferro do Create, controlador com um tubo eletrónico | Nos dois sentidos: o datacenter precisa de aço e de circuitos do Mekanism, e os computadores dos outros mods precisam de chips do datacenter (ver [Integração](#integração-uptime-advanced)) |
| Economia | Contratos pagam o triplo; sem mapeamento SAN obrigatório | Contratos pagam o dobro; ventoinhas com metade do efeito (um rack cheio precisa de 5 ou de um chiller) |
| Quests (FTB Quests) | 127: o Roteiro (6 estágios) e 20 capítulos em 5 grupos: Advanced Datacenter, Create, Powah, Ad Astra, Logística | 152: o Roteiro (7 estágios) e 26 capítulos em 9 grupos: Advanced Datacenter, Immersive Engineering, Mekanism, Modern Industrialization, Oritech, Extreme Reactors, Computadores, Ad Astra, Logística |
| Computadores | (sem CC: Tweaked: a versão da CurseForge não funciona com o Create 6) | CC: Tweaked + Advanced Peripherals, XNet |
| Início | Herdaste uma empresa de hosting falida: num mundo novo aparece ao lado do spawn uma sala de servidores em ruínas, com dois racks mortos, a carta do liquidatário num atril e um baú com o que sobrou (`shared/kubejs/server_scripts/uptime_story.js`) | Igual |
| Menu | Logótipo UPTIME azul, "DATACENTER", panorama de uma sala de servidores e frases de sysadmin | Logótipo laranja com "ADVANCED", o mesmo panorama e frases |
| Em ambos | Ad Astra, Storage Drawers, Sophisticated Backpacks, JEI, Jade, Sodium + Iris | |

A lista completa e as versões estão em `packs/<pack>/MODS.md`.

## Instalar (beta)

Os dois packs estão em **beta**: o servidor arranca, as quests carregam e o Uptime foi jogado de ponta a ponta no playtest 6 (até ao Mainframe Exascale e ao dia sem falhas). Estão na **CurseForge**, aprovados: [Uptime](https://www.curseforge.com/minecraft/modpacks/uptime) e [Uptime Advanced](https://www.curseforge.com/minecraft/modpacks/uptime-advanced), e em cada [lançamento](https://github.com/DarkGooden/uptime/releases) do GitHub, como `.zip` de pack da CurseForge, que se abre na **app da CurseForge** ou no **Prism Launcher** (Adicionar instância → Importar). Problemas e opiniões sobre o ritmo vão para os [Issues](https://github.com/DarkGooden/uptime/issues).

## Construir

Requer Python 3 com `requests` (e `Pillow` para o `questbook.py`).

```bash
python build.py               # dist/Uptime-<v>.zip e dist/Uptime-Advanced-<v>.zip
python build.py uptime        # só um pack
python build.py --update      # atualiza os mods para os ficheiros mais recentes
```

O `build.py` usa os ficheiros fixados em `packs/<pack>/lock.json` (id do ficheiro na CurseForge), por isso cada build sai igual. Da primeira vez, com `--update` ou quando a lista de mods muda, vai buscar à CurseForge o ficheiro NeoForge 1.21.1 mais recente de cada mod que ainda não esteja fixado, e as dependências obrigatórias, e reescreve o `lock.json`. Também gera as quests (`quests.py`) e depois o `.zip`, com o `manifest.json`, o `modlist.html` e os `overrides`.

A API da CurseForge pede uma chave: com `CF_API_KEY` (de [console.curseforge.com](https://console.curseforge.com)) usa a API oficial; sem chave usa o espelho público `api.curse.tools`.

O Advanced Datacenter vem de `../datacenter/build/libs`. A CurseForge só aceita packs com mods que estejam lá, por isso, depois de o mod ser publicado, põe os ids no `pack.json`: `"datacenter": {"project": <id do projeto>, "file": <id do ficheiro>}`. Sem isso o jar vai dentro do pack, em `overrides/mods`, o que serve para testar mas não para publicar.

Versões fixadas à mão, porque a CurseForge não tem as mais recentes:
- **CC: Tweaked 1.113.1** e **Advanced Peripherals 0.7.49a** (Advanced): o CC: Tweaked deixou de publicar na CurseForge em 2024, e o Advanced Peripherals mais recente pede uma versão mais nova.
- **Create: New Age 1.1.7c** (Uptime): a 1.2.0 recusa arrancar com o CC: Tweaked antigo. O Uptime ficou sem CC: Tweaked, porque o 1.113.1 rebenta com o Create 6.

## Testar

```bash
JAVA_HOME=<jdk21> ./test_boot.sh uptime            # ou uptime-advanced
```

Este script descarrega os mods do servidor para `test/<pack>` e arranca um servidor dedicado através do ambiente de desenvolvimento do Advanced Datacenter (`./gradlew runServer -PserverDir=...`). Depois mostra o resultado (`BOOT OK`), os erros e o log do KubeJS, e verifica as quests:

- `QUESTS OK`: cada quest carregou no FTB Quests com as tarefas, recompensas e dependências que o `quests.py` gerou (o teste compara as contagens, quest a quest). Também mostra quantos capítulos e grupos carregaram e alguns títulos já traduzidos.
- `QUEST ITEMS OK`: todos os itens usados (tarefas, recompensas, ícones) existem no jogo.
- Com `--playtest` (`./test_boot.sh <pack> --playtest`), corre também o `playtest.js`: monta pequenos datacenters com comandos, avança **uma hora de jogo** com `/tick sprint` (cerca de 20 s) e mostra o que renderam, com a configuração do pack. Ver [Equilíbrio](#equilíbrio).
- No log do KubeJS: `11/11 recipe ties applied` e `3/3 recipe rewrites loaded` (Advanced), ou `2/2` (Uptime). Uma ligação de receitas que deixe de funcionar, por exemplo depois de um mod ser atualizado, aparece como aviso.

### Jogar com o Claude (MCP `mcplay`)

O `tools/mcplay/server.js` é um servidor MCP sem dependências. Põe o Claude a jogar um pack como jogador de sobrevivência, sem cliente nem screenshots, e cada ação custa uma linha de JSON. O `.mcp.json` deste repositório já o regista no Claude Code: depois de abrir uma sessão aqui, aprova o servidor `mcplay`.

Ferramentas:
- `start {pack, fresh}`: corre `play_server.sh`, um servidor do pack com RCON (porta 25575) e `[dev] botCommands = true`. O mundo fica de uma vez para a outra; `fresh` começa um novo.
- `bot {action}`: uma ação do bot `/dcbot` do Advanced Datacenter, como `break 10 64 -3`, `craft minecraft:furnace` ou `recipes datacenter:server_rack`. Ver a [wiki do mod](https://github.com/DarkGooden/datacenter/wiki/Desenvolvimento#bot-de-teste-dcbot).
- `cmd {command}`: um comando de consola, para inspecionar.
- `wait {seconds}`: deixa o jogo correr.
- `log {pattern}`: mostra o log do servidor.
- `stop`: para o servidor e guarda o mundo e o bot.

Por exemplo: *"joga o Uptime desde o início até teres o primeiro rack a funcionar e diz-me onde ficaste preso"*.

### Jogar com amigos

`./host_server.sh <pack> [--fresh]` corre um servidor normal do pack em `test/<pack>-host`: contas reais (`online-mode`), whitelist ligada da primeira vez (muda-se no `server.properties`) e porta 25565 só em `127.0.0.1`. Para entrarem de fora sem mostrar o IP de casa, usa um túnel como o [playit.gg](https://playit.gg) (túnel "Minecraft Java" para `127.0.0.1:25565`); os amigos instalam o pack da CurseForge e entram pelo endereço do túnel.

## Estrutura

- `packs/<pack>/pack.json`: nome, versão, NeoForge, lista de mods (slugs da CurseForge) e `client_only`, os mods que o servidor não leva.
- `packs/<pack>/overrides/`: configs (`config/datacenter-common.toml`) e scripts (`kubejs/`).
- `packs/<pack>/lock.json`: ficheiros fixados dos mods (ids da CurseForge).
- `quests.py`, `quests_mods.py`, `quests_lib.py`: as quests dos dois packs (dados em Python): o datacenter, os outros mods e as peças comuns. Geram `overrides/config/ftbquests/quests/` (capítulos, grupos e traduções em `lang/`). Não edites os SNBT gerados: muda o Python.
- `playtest.js`: o teste de jogo simulado (só para o `test_boot.sh --playtest`, não vai nos packs).
- `quests_en.py`: o inglês das descrições mais antigas, linha a linha (as novas têm o inglês ao lado do português).
- `questbook.py`: o aspeto do livro de quests. Pega no tema do FTB Quests, troca as cores pelas dos ecrãs do mod (painéis ardósia escuros, destaque azul, verde para o que está feito) e desenha o fundo do mapa como chão técnico de datacenter, em `shared/kubejs/assets/`. Corre outra vez depois de atualizar o FTB Quests.
- `preview_quests.sh <pack> [quest ...]`: tira capturas do livro de quests sem jogar (um cliente do pack, com algumas quests feitas para se verem todos os estados) em `test/<pack>-client/screenshots/`. Serve para ver mudanças ao tema ou à arrumação. As capturas saem em inglês; `LANG_CODE=pt_pt` mostra o livro em português, e `STAGES_DONE=N` faz os primeiros N estágios, como um jogador, para ver que capítulos já abriram. `GUIDE="index heat"` também abre essas páginas do guia do mod, `WORLD=<pasta>` joga uma cópia de outro mundo e `RUN_FILE=<ficheiro>` corre comandos no servidor antes das capturas (o `tools/incidents.txt` provoca os seis incidentes no mundo do playtest 6).
- `snap_play.sh <pack> <pasta> "nome x y z yaw pitch"...`: capturas de um playtest a decorrer: um cliente do pack entra no servidor do `play_server.sh` como o espectador "Camera", voa até cada ponto, tira a captura sem o HUD (jogo em inglês) e sai, sem parar o bot.
- `menu_art.py`: gera a arte do menu principal: o logótipo **UPTIME** (e a linha por baixo, "DATACENTER" ou "ADVANCED") que substitui o do Minecraft, em `packs/<pack>/overrides/kubejs/assets/minecraft/textures/gui/title/`, e as frases amarelas (`shared/kubejs/assets/minecraft/texts/splashes.txt`). O KubeJS carrega-os como resource pack, sempre ligado.
- `panorama.sh [pack]`: refaz o panorama do menu principal a partir de um mundo novo com uma sala de servidores (a cena de showcase do mod, fechada com paredes, teto e luzes), guarda as 6 faces em `shared/kubejs/assets/minecraft/textures/gui/title/background/`, tira capturas da ruína do início e do menu principal (em `test/<pack>-client/screenshots/`). `MENU_ONLY=1` só tira a captura do menu.
- `art.py`: gera `art/<pack>/icon.png` (ícone 512×512, desenhado com as texturas do mod) e `art/<pack>/gallery/` (capturas do mod com o nome do pack), para a página da CurseForge.
- `shared/`: ficheiros comuns aos dois packs: o tema do livro de quests e `config/ftbquests-client.snbt`, com a lista de capítulos sempre aberta à esquerda (`chapter_panel_pinned`).

## Quests

O livro é o **FTB Quests**. À esquerda há um **grupo por mod** (Advanced Datacenter, Create, Mekanism...), e cada grupo abre-se para mostrar os seus **capítulos**. Cada capítulo é uma linha de evolução, e as quests ligam-se entre mods onde as receitas do pack os ligam: o Controlador do datacenter espera pelo tubo de eletrões do Create, o QIO do Mekanism pelos chips do datacenter, e assim por diante (ver [Integração](#integração-uptime-advanced)).

No topo do livro está o **Roteiro**: uma coluna por estágio (Uptime: Era Mecânica → Eletricidade → Garagem → Startup → Fábrica e Espaço → Hyperscaler; Advanced: Vapor e Aço → Energia → Garagem → Fábrica de Chips → Startup → Indústria Pesada → Última Fronteira). Cada coluna mostra as quests principais desse estágio, de vários mods, como ligações para as quests dos capítulos (completas no capítulo e fica feito no Roteiro). Por cima está a quest do estágio, que se confirma quando todas estão feitas e dá a recompensa do estágio.

Os capítulos **abrem-se à medida que se joga**: as primeiras quests de um capítulo ficam escondidas até as dependências estarem feitas, e o resto do capítulo aparece com elas. Um capítulo cujas primeiras quests não dependem de nada abre logo, ou abre com um estágio (`opens` no `STAGES` do `quests.py`: por exemplo o Powah abre com a Era Mecânica e a Fábrica de Chips com a Garagem). Não há itens bloqueados: os estágios só arrumam o livro.

- **Advanced Datacenter:** Garagem → Startup → Fábrica de Chips → Hyperscaler → Nuvem → Fim de Jogo, e **Incidentes**.
- **Uptime:** Create (Primeiros Passos, Latão e Eletrónica, Processamento, Logística, Energia), Powah (Básico, Geração), Ad Astra (Foguetões, Lua e Marte) e Logística (Pipez, Storage Drawers, mochilas, Waystones).
- **Uptime Advanced:** Immersive Engineering (Aço, Energia, Indústria), Mekanism (Início, Minério, Geração, Datacenter), Modern Industrialization (Vapor, Elétrica), Oritech, Extreme Reactors (Reator, Turbina), Computadores (CC: Tweaked, Advanced Peripherals, XNet), Ad Astra e Logística.

### Como o livro guia o jogador

O datacenter é um mod novo e com muitas peças, por isso o livro ensina-o aos poucos, como fazem os modpacks de progressão (Create: Above and Beyond, GregTech: New Horizons):

- **Um objetivo por capítulo**: a primeira quest de cada capítulo diz o que se vai construir e porquê.
- **Quests de lição** (opcionais): explicam uma ideia sem pedir itens (ler os LEDs de um rack, o corredor frio e o quente, o PUE) e confirmam-se com um clique.
- **Ligações ao guia do mod**: as descrições têm links que abrem a página certa do guia do Advanced Datacenter (GuideME, com cenas 3D). A tecla **G** num item do mod faz o mesmo.
- **Pontes entre mods**: quests que mostram onde outro mod resolve um problema do datacenter (no Uptime, o Furnator e o reator do Powah para a energia do datacenter; no Advanced, o gerador termoelétrico do Mekanism, o Extreme Reactors e a fissão), e recompensas que dão a peça difícil do passo seguinte (o foguetão dá a plataforma de lançamento).
- **Quests escondidas**: o que vem depois fica invisível até ser preciso, para o livro não assustar no início.
- **Incidentes**: um capítulo de post-mortems. Cada quest abre quando o problema acontece pela primeira vez (um rack sobreaquecido, um apagão, uma falha de SLA, um cliente que cancela, núcleos a menos, um disco que fica de reserva), através dos avanços escondidos do mod, e explica o que correu mal e como evitar.

A arrumação de cada capítulo é automática (`layout()` no `quests.py`), a partir das dependências: uma coluna por passo, o caminho mais comprido numa linha a direito ao centro, os ramos que alimentam esse caminho por cima e os outros por baixo. A forma diz o tipo de quest: **hexágono** para o início e o fim do capítulo, **engrenagem** para uma máquina multibloco, **quadrado** para o caminho principal e **círculo** para os ramos.

- **Uptime:** a Fábrica de Chips é opcional, porque as receitas simples fazem os chips na mesa de crafting.
- **Uptime Advanced:** com as receitas realistas, as placas de circuito só saem do Reator Químico e os CPUs do Testador de Chips. Por isso a Garagem começa nas máquinas e o primeiro servidor fica na Fábrica de Chips. O controlador depende do aço do Immersive Engineering e dos circuitos avançados do Mekanism, por causa da receita do KubeJS.
- Títulos, subtítulos e descrições estão em português (`pt_pt`, `pt_br`) e em inglês (`en_us`, também para as outras línguas): o FTB Quests mostra a língua do jogo. O build falha se faltar o inglês de alguma linha.
- Os ids das quests são fixos (um hash do nome no Python), por isso uma versão nova do pack mantém o progresso dos jogadores.
- A crypto do mod (Consola Cripto, DataCoin, Carteira) está desligada desde o Advanced Datacenter 0.9.0, por isso as recompensas e o Fim de Jogo usam esmeraldas.

## Integração (Uptime Advanced)

O datacenter fica por cima da indústria, e os computadores da indústria passam a usar silício do datacenter:

| Item | Passa a precisar de | Em vez de |
|---|---|---|
| Rack, Controlador | aço (`#c:ingots/steel`) | ferro |
| Controlador | circuito avançado do Mekanism | diamante |
| Gateway Cloud | núcleo de teletransporte do Mekanism | pérola do End |
| Computador avançado (CC: Tweaked) | CPU básico | redstone |
| Portas de computador do reator e da turbina (Extreme Reactors) | chip controlador | bloco de ouro |
| Digital Miner (Mekanism) | CPU Pro | circuitos básicos |
| Drive QIO (Mekanism) | chips NAND | circuitos finais |
| Drive Array QIO (Mekanism) | chips controladores | circuitos finais |
| Nucleossintetizador antiprotónico (Mekanism) | CPU Extreme | circuitos finais |
| Processing Unit (Modern Industrialization) | CPU Pro | ALU |
| Advanced Computing Engine (Oritech) | wafers de silício do datacenter | wafers do Oritech |

O Digital Miner e o Drive Array QIO (receitas `mek_data` do Mekanism) e o Advanced Computing Engine (Forja Atómica do Oritech) não se conseguem editar com o KubeJS, por isso são substituídos pela receita inteira, com o mesmo id.

## Equilíbrio

Valores **medidos** com `./test_boot.sh <pack> --playtest`: uma hora de jogo simulada, com a configuração de cada pack. Foram medidos com a crypto ligada (Advanced Datacenter 0.8); desde a 0.9 os contratos são a única fonte de dinheiro.

| Numa hora de jogo | Uptime | Uptime Advanced |
|---|---|---|
| 1 contrato Básico (8 núcleos, 1 servidor) | 18 esmeraldas | 12 esmeraldas |
| Business / Enterprise (contas a partir do Básico) | ≈ 72 / 288 esmeraldas | ≈ 48 / 192 esmeraldas |
| Rack cheio (8 CPUs Pro), sem ventoinhas | crítico em menos de 5 min, desliga-se e volta | crítico e fica crítico (dados corrompem) |
| Rack cheio com 3 ventoinhas | à temperatura ambiente | crítico |
| Rack cheio com 5 ventoinhas | à temperatura ambiente | à temperatura ambiente |
| Contrato sem mapeamento SAN | paga (o mapeamento está desligado) | não paga: fica em dívida até mapeares |

O primeiro teste mostrou que as contas feitas à mão estavam erradas: o `contractCycle` é em **segundos** (1200 s = 20 min) e não em ticks. Com os valores anteriores, um contrato Básico rendia menos do que uma GPU, 20 vezes menos do que as contas diziam. A afinação atual:

- Os contratos são a principal fonte de dinheiro: um Básico rende 2,5× uma GPU no Uptime e 1,7× no Advanced. (A mineração de crypto, medida aqui, está desligada desde a 0.9.0.)
- **Uptime:** pagamentos ×3 e `requireMapping = false`. A Consola SAN só aparece no capítulo 4, e sem mapeamento o primeiro cliente não pagava.
- **Advanced:** pagamentos ×2 e `fanCooling` a 0,025. As ventoinhas continuam a chegar para racks pequenos, mas um rack cheio precisa de 5 ou de arrefecimento a sério. O mapeamento SAN continua obrigatório, e a quest do primeiro contrato pede a Consola SAN e explica porquê.

### O que ver ao jogar

O teste simulado mede o rendimento e o calor, mas não diz se o ritmo é divertido. Ao jogar, repara em:

1. **Garagem (Advanced):** quanto tempo demora do primeiro gerador ao primeiro servidor a funcionar? Se passar de 3–4 horas, baixar custos na Fábrica de Chips.
2. **Calor (Advanced):** um rack cheio precisa de 5 ventoinhas. A quest dos chillers aparece antes de os racks encherem?
3. **SAN (Advanced):** pedir a Consola SAN no primeiro contrato é pesado demais nessa altura?
4. **Espaço:** o Cloud Gateway na Lua compensa a latência e o custo em FE?
5. **Recompensas das quests:** são úteis no momento em que se recebem?

Os valores mudam-se em `packs/<pack>/overrides/config/datacenter-common.toml` (explicados na [wiki do mod](https://github.com/DarkGooden/datacenter/blob/main/docs/wiki/Configuracao.md)) e as quests no `quests.py`.

## Publicar uma versão

1. Subir `version` nos dois `packs/<pack>/pack.json` (enquanto for beta: `1.0.0-beta.N`).
2. `python build.py` e `./test_boot.sh <pack>` (e `--playtest` se a economia ou o calor mudaram).
3. Commit, tag `vX.Y.Z` e release no GitHub com os dois `.zip` (marcada como *pre-release* enquanto for beta).
4. **CurseForge:** ficheiro novo em cada projeto com o `.zip`, Minecraft 1.21.1, NeoForge, tipo *beta*. As imagens da página estão em `art/` (`python art.py` refá-las).

Se o Advanced Datacenter tiver uma versão nova, publica-a primeiro na CurseForge e põe o id do ficheiro novo no `pack.json` (`"datacenter"`), porque o pack só pode apontar para um ficheiro que já lá esteja.

## A seguir

- ~~Passar da beta do Modrinth para a CurseForge~~: feito a 2026-12-22 (projetos do Modrinth apagados).
- Jogar os dois packs e afinar com a lista acima; ler os Issues dos jogadores da beta.
