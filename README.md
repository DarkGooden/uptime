# Uptime e Uptime Advanced

Dois modpacks para **Minecraft 1.21.1 / NeoForge** construídos à volta do [Advanced Datacenter](https://github.com/DarkGooden/datacenter).

| | **Uptime** | **Uptime Advanced** |
|---|---|---|
| Estilo | Descontraído: constrói bonito, nada se perde | Hardcore: racks que queimam, discos que corrompem, clientes que saem |
| Datacenter | `CASUAL`, receitas `SIMPLE` | `HARDCORE`, receitas `REALISTIC` (cadeia de chips completa), clientes saem à 2.ª falha |
| Energia | Create (+ New Age), Powah (com painéis solares) | Mekanism + Generators, Extreme Reactors, Immersive Engineering |
| Indústria | Create | Mekanism, Immersive Engineering, Modern Industrialization, Oritech |
| Logística | Pipez | XNet |
| Integração (KubeJS) | Racks com chapas de ferro do Create, controlador com um tubo eletrónico | Nos dois sentidos: o datacenter precisa de aço e de circuitos do Mekanism, e os computadores dos outros mods precisam de chips do datacenter (ver [Integração](#integração-uptime-advanced)) |
| Loja do DataCoin | Componentes, latão, aço energizado | Componentes, circuitos finais e polónio do Mekanism |
| Economia | Contratos pagam o triplo; sem mapeamento SAN obrigatório | Contratos pagam o dobro; ventoinhas com metade do efeito (um rack cheio precisa de 5 ou de um chiller); netherite a 64 DC |
| Quests | 55, em 7 capítulos | 59, em 7 capítulos; as máquinas vêm antes da rede, porque as placas só saem delas |
| Em ambos | CC: Tweaked + Advanced Peripherals, Ad Astra, Storage Drawers, Sophisticated Backpacks, JEI, Jade, quests (Heracles), Sodium + Iris | |

A lista completa e as versões estão em `packs/<pack>/MODS.md`.

## Instalar (beta)

Os dois packs estão em **beta**: o servidor arranca, as quests carregam e a economia foi medida num teste simulado, mas ainda ninguém os jogou de ponta a ponta. Estão no Modrinth ([Uptime](https://modrinth.com/modpack/uptime-modpack), [Uptime Advanced](https://modrinth.com/modpack/uptime-advanced)) e em cada [lançamento](https://github.com/DarkGooden/uptime/releases) do GitHub, como `.mrpack`, que se abre no **Modrinth App**, no **Prism Launcher** ou no **ATLauncher**. Problemas e opiniões sobre o ritmo vão para os [Issues](https://github.com/DarkGooden/uptime/issues).

## Construir

Requer Python 3 com `requests`.

```bash
python build.py               # dist/Uptime-<v>.mrpack e dist/Uptime-Advanced-<v>.mrpack
python build.py uptime        # só um pack
python build.py --update      # atualiza os mods para as versões mais recentes
```

O `build.py` usa as versões fixadas em `packs/<pack>/lock.json`, por isso cada build sai igual. Da primeira vez, com `--update` ou quando a lista de mods muda, vai buscar ao Modrinth a versão NeoForge 1.21.1 mais recente de cada mod e as dependências obrigatórias, e reescreve o `lock.json`. Também gera as quests (`quests.py`) e depois o `.mrpack`. Abre-o no **Modrinth App**, no **Prism Launcher** ou no **ATLauncher**.

O Advanced Datacenter vem de `../datacenter/build/libs`. Se esse jar exato estiver no [Modrinth](https://modrinth.com/mod/advanced-datacenter) (procurado pelo hash), o pack descarrega-o de lá, porque o Modrinth não aceita packs com jars externos; senão vai dentro do pack, em `overrides/mods`. Enquanto o projeto está em rascunho ou em revisão, o Modrinth só o mostra com `MODRINTH_TOKEN` definido.

## Testar

```bash
JAVA_HOME=<jdk21> ./test_boot.sh uptime            # ou uptime-advanced
```

Este script descarrega os mods do servidor para `test/<pack>` e arranca um servidor dedicado através do ambiente de desenvolvimento do Advanced Datacenter (`./gradlew runServer -PserverDir=...`). Depois mostra o resultado (`BOOT OK`), os erros e o log do KubeJS, e verifica as quests:

- `QUESTS OK`: cada quest carregou com as tarefas, recompensas e dependências que o `quests.py` gerou. O Heracles descarta sem aviso uma tarefa que não consegue ler, por isso o teste compara as contagens.
- `QUEST ITEMS OK`: todos os itens usados (tarefas, recompensas, ícones) existem no jogo. O Heracles troca um item desconhecido por ar ou por um mapa, também sem aviso.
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

`./host_server.sh <pack> [--fresh]` corre um servidor normal do pack em `test/<pack>-host`: contas reais (`online-mode`), whitelist ligada da primeira vez (muda-se no `server.properties`) e porta 25565 só em `127.0.0.1`. Para entrarem de fora sem mostrar o IP de casa, usa um túnel como o [playit.gg](https://playit.gg) (túnel "Minecraft Java" para `127.0.0.1:25565`); os amigos instalam o `.mrpack` da release e entram pelo endereço do túnel.

## Estrutura

- `packs/<pack>/pack.json`: nome, versão, NeoForge e lista de mods (slugs do Modrinth).
- `packs/<pack>/overrides/`: configs (`config/datacenter-common.toml`) e scripts (`kubejs/`).
- `packs/<pack>/lock.json`: versões fixadas dos mods.
- `quests.py`: as quests dos dois packs (dados em Python). Gera `overrides/config/heracles/` e as traduções dos títulos em `overrides/kubejs/assets/uptime/lang/`. Não edites os JSON gerados: muda o `quests.py`.
- `playtest.js`: o teste de jogo simulado (só para o `test_boot.sh --playtest`, não vai nos packs).
- `quests_en.py`: o inglês das descrições, linha a linha.
- `questbook.py`: o aspeto do livro de quests. Pinta as texturas do Heracles com as cores dos ecrãs do mod (painéis ardósia escuros, destaque azul, o mapa como chão técnico de datacenter) e escreve-as, com o `theme.json` das cores do texto, em `shared/kubejs/assets/heracles/`. Corre outra vez depois de atualizar o Heracles.
- `preview_quests.sh <pack> [quest ...]`: tira capturas do livro de quests sem jogar (um cliente do pack, com algumas quests feitas para se verem todos os estados) em `test/<pack>-client/screenshots/`. Serve para ver mudanças ao tema ou à arrumação.
- `art.py`: gera `art/<pack>/icon.png` (ícone 512×512, desenhado com as texturas do mod) e `art/<pack>/gallery/` (capturas do mod com o nome do pack), para a página do Modrinth.
- `shared/`: ficheiros comuns aos dois packs. Inclui `kubejs/client_scripts/heracles_client_fix.js`: o Heracles 2.0.3 no NeoForge não prepara o cliente para as quests de um servidor dedicado, e sem este script o jogador é desligado ao entrar ("Failed to decode packet ... heracles/sync_quests").

## Quests

A arrumação de cada capítulo é automática (`layout()` no `quests.py`), a partir das dependências: uma coluna por passo, o caminho mais comprido numa linha a direito ao centro, os ramos que alimentam esse caminho por cima e os outros por baixo. A moldura diz o tipo de quest: **hexágono** para o início e o fim do capítulo, **engrenagem** para uma máquina multibloco, **quadrado** para o caminho principal e **círculo** para os ramos. O capítulo inteiro vê-se desde o início, com as quests por abrir a cinzento.

Capítulos: **Garagem → Startup → Fábrica de Chips → Hyperscaler → Energia → Espaço → Fim de Jogo**. Os capítulos abrem por ordem: o primeiro servidor abre a Startup, o contrato Business abre o Hyperscaler e o Espaço, e o contrato Enterprise abre o Fim de Jogo. A Energia está aberta desde o início, porque é precisa logo.

- **Uptime:** a Fábrica de Chips é opcional, porque as receitas simples fazem os chips na mesa de crafting.
- **Uptime Advanced:** com as receitas realistas, as placas de circuito só saem do Reator Químico e os CPUs do Testador de Chips. Por isso a Garagem começa nas máquinas e o primeiro servidor fica na Fábrica de Chips. O controlador também depende do Infusor Metalúrgico do Mekanism, por causa da receita do KubeJS.
- Os títulos e subtítulos têm inglês e português. O Heracles não traduz descrições, por isso cada uma tem o texto em português e, por baixo, um bloco **English** que se abre com um clique. As traduções estão em `quests_en.py`, e o build falha se faltar alguma.

## Integração (Uptime Advanced)

O datacenter fica por cima da indústria, e os computadores da indústria passam a usar silício do datacenter:

| Item | Passa a precisar de | Em vez de |
|---|---|---|
| Rack, Controlador | aço (`#c:ingots/steel`) | ferro |
| Controlador | circuito avançado do Mekanism | diamante |
| Consola Cripto | circuito de elite do Mekanism | ouro |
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

Valores **medidos** com `./test_boot.sh <pack> --playtest`: uma hora de jogo simulada, com a configuração de cada pack (1 DC ≈ 2 esmeraldas).

| Numa hora de jogo | Uptime | Uptime Advanced |
|---|---|---|
| 1 GPU básica a minerar (custa 8–10 DC) | 3,6 DC | 3,6 DC |
| 1 contrato Básico (8 núcleos, 1 servidor) | 18 esmeraldas ≈ 9 DC | 12 esmeraldas ≈ 6 DC |
| Business / Enterprise (contas a partir do Básico) | ≈ 36 / 144 DC | ≈ 24 / 96 DC |
| Rack cheio (8 CPUs Pro), sem ventoinhas | crítico em menos de 5 min, desliga-se e volta | crítico e fica crítico (dados corrompem) |
| Rack cheio com 3 ventoinhas | à temperatura ambiente | crítico |
| Rack cheio com 5 ventoinhas | à temperatura ambiente | à temperatura ambiente |
| Contrato sem mapeamento SAN | paga (o mapeamento está desligado) | não paga: fica em dívida até mapeares |

O primeiro teste mostrou que as contas feitas à mão estavam erradas: o `contractCycle` é em **segundos** (1200 s = 20 min) e não em ticks. Com os valores anteriores, um contrato Básico rendia menos do que uma GPU, 20 vezes menos do que as contas diziam. A afinação atual:

- Os contratos são a principal fonte de dinheiro: um Básico rende 2,5× uma GPU no Uptime e 1,7× no Advanced. A mineração fica como rendimento extra e não precisa de clientes.
- **Uptime:** pagamentos ×3, mineração normal (0,001 DC/s por hash) e `requireMapping = false`. A Consola SAN só aparece no capítulo 4, e sem mapeamento o primeiro cliente não pagava.
- **Advanced:** pagamentos ×2 e `fanCooling` a 0,025. As ventoinhas continuam a chegar para racks pequenos, mas um rack cheio precisa de 5 ou de arrefecimento a sério. O mapeamento SAN continua obrigatório, e a quest do primeiro contrato pede a Consola SAN e explica porquê.

### O que ver ao jogar

O teste simulado mede o rendimento e o calor, mas não diz se o ritmo é divertido. Ao jogar, repara em:

1. **Garagem (Advanced):** quanto tempo demora do primeiro gerador ao primeiro servidor a funcionar? Se passar de 3–4 horas, baixar custos na Fábrica de Chips.
2. **Calor (Advanced):** um rack cheio precisa de 5 ventoinhas. A quest dos chillers aparece antes de os racks encherem?
3. **SAN (Advanced):** pedir a Consola SAN no primeiro contrato é pesado demais nessa altura?
4. **Loja:** comprar CPUs Extreme salta a Fábrica de Chips cedo demais?
5. **Espaço:** o Cloud Gateway na Lua compensa a latência e o custo em FE?
6. **Recompensas das quests:** são úteis no momento em que se recebem?

Os valores mudam-se em `packs/<pack>/overrides/config/datacenter-common.toml` (explicados na [wiki do mod](https://github.com/DarkGooden/datacenter/blob/main/docs/wiki/Configuracao.md)) e as quests no `quests.py`.

## Publicar uma versão

1. Subir `version` nos dois `packs/<pack>/pack.json` (enquanto for beta: `1.0.0-beta.N`).
2. `python build.py` e `./test_boot.sh <pack>` (e `--playtest` se a economia ou o calor mudaram).
3. Commit, tag `vX.Y.Z` e release no GitHub com os dois `.mrpack` (marcada como *pre-release* enquanto for beta).
4. **Modrinth:** versão nova em cada projeto ([uptime-modpack](https://modrinth.com/modpack/uptime-modpack), [uptime-advanced](https://modrinth.com/modpack/uptime-advanced)) com o `.mrpack`, Minecraft 1.21.1, NeoForge, tipo *beta* e ambiente "cliente e servidor". As imagens da página estão em `art/` (`python art.py` refá-las).

Se o Advanced Datacenter tiver uma versão nova, lança-a primeiro no Modrinth: o `build.py` só a vai buscar lá depois de o jar estar publicado. Enquanto o mod estiver em revisão, a API só o encontra com `MODRINTH_TOKEN`; sem token, passa o link do jar no CDN (botão de download da versão): `DATACENTER_URL=https://cdn.modrinth.com/data/K1IMLVYd/versions/<id>/advanced-datacenter-<versão>.jar python build.py` (o `build.py` confirma que é o mesmo jar).

## A seguir

- Publicados no Modrinth como beta em 2026-12-08, à espera da revisão.
- Jogar os dois packs e afinar com a lista acima; ler os Issues dos jogadores da beta.
- CurseForge: precisa de um formato de pack diferente (`manifest.json`) e de todos os mods lá; fica para depois.
