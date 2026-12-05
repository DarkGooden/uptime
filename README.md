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
| Economia | Contratos pagam o normal; mineração a dobrar (0,002 DC/s por hash) | Ciclo de contrato de 2 min e metade do pagamento; netherite a 64 DC |
| Quests | 55, em 7 capítulos | 59, em 7 capítulos; as máquinas vêm antes da rede, porque as placas só saem delas |
| Em ambos | CC: Tweaked + Advanced Peripherals, Ad Astra, Storage Drawers, Sophisticated Backpacks, JEI, Jade, quests (Heracles), Sodium + Iris | |

A lista completa e as versões estão em `packs/<pack>/MODS.md`.

## Construir

Requer Python 3 com `requests`.

```bash
python build.py               # dist/Uptime-<v>.mrpack e dist/Uptime-Advanced-<v>.mrpack
python build.py uptime        # só um pack
python build.py --update      # atualiza os mods para as versões mais recentes
```

O `build.py` usa as versões fixadas em `packs/<pack>/lock.json`, por isso cada build sai igual. Da primeira vez, com `--update` ou quando a lista de mods muda, vai buscar ao Modrinth a versão NeoForge 1.21.1 mais recente de cada mod e as dependências obrigatórias, e reescreve o `lock.json`. Também gera as quests (`quests.py`) e depois o `.mrpack`. Abre-o no **Modrinth App**, no **Prism Launcher** ou no **ATLauncher**.

O Advanced Datacenter ainda não está no Modrinth, por isso o jar (`../datacenter/build/libs`) vai dentro do pack, em `overrides/mods`. Quando estiver publicado no Modrinth, basta pô-lo na lista `mods` do `pack.json`, porque o Modrinth não aceita packs com jars externos.

## Testar

```bash
JAVA_HOME=<jdk21> ./test_boot.sh uptime            # ou uptime-advanced
```

Este script descarrega os mods do servidor para `test/<pack>` e arranca um servidor dedicado através do ambiente de desenvolvimento do Advanced Datacenter (`./gradlew runServer -PserverDir=...`). Depois mostra o resultado (`BOOT OK`), os erros e o log do KubeJS, e verifica as quests:

- `QUESTS OK`: cada quest carregou com as tarefas, recompensas e dependências que o `quests.py` gerou. O Heracles descarta sem aviso uma tarefa que não consegue ler, por isso o teste compara as contagens.
- `QUEST ITEMS OK`: todos os itens usados (tarefas, recompensas, ícones) existem no jogo. O Heracles troca um item desconhecido por ar ou por um mapa, também sem aviso.
- No log do KubeJS: `11/11 recipe ties applied` e `3/3 recipe rewrites loaded` (Advanced), ou `2/2` (Uptime). Uma ligação de receitas que deixe de funcionar, por exemplo depois de um mod ser atualizado, aparece como aviso.

## Estrutura

- `packs/<pack>/pack.json`: nome, versão, NeoForge e lista de mods (slugs do Modrinth).
- `packs/<pack>/overrides/`: configs (`config/datacenter-common.toml`) e scripts (`kubejs/`).
- `packs/<pack>/lock.json`: versões fixadas dos mods.
- `quests.py`: as quests dos dois packs (dados em Python). Gera `overrides/config/heracles/` e as traduções dos títulos em `overrides/kubejs/assets/uptime/lang/`. Não edites os JSON gerados: muda o `quests.py`.
- `quests_en.py`: o inglês das descrições, linha a linha.
- `art.py`: gera `art/<pack>/icon.png` (ícone 512×512, desenhado com as texturas do mod) e `art/<pack>/gallery/` (capturas do mod com o nome do pack), para a página do Modrinth.
- `shared/`: ficheiros comuns aos dois packs.

## Quests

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

Contas de base, com os valores do mod (1 DC ≈ 2 esmeraldas):

| | Rende | Notas |
|---|---|---|
| GPU a minerar | 3,6 DC/h (Uptime: 7,2) | Custa 8 DC: paga-se em ~2 h (Uptime: ~1 h) |
| GPU Pro | 14,4 DC/h (Uptime: 28,8) | 4 hashes |
| Contrato Básico (8 núcleos) | 120 esmeraldas/h ≈ 57 DC/h (Advanced: 30 esm./h ≈ 14 DC/h) | Por defeito vale 16 GPUs: no Advanced o pagamento desce |
| Contrato Enterprise (128 núcleos) | 1920 esm./h (Advanced: 480) | |

O Uptime fica generoso de propósito. No Advanced os contratos continuam a ser a melhor fonte de dinheiro, mas a loja deixa de dar netherite por 25 minutos de trabalho.

### O que ver ao jogar

Isto ainda não foi jogado: as contas acima são a primeira afinação. Ao testar, repara em:

1. **Garagem (Advanced):** quanto tempo demora do primeiro gerador ao primeiro servidor a funcionar? Se passar de 3–4 horas, baixar custos na Fábrica de Chips.
2. **Primeiro contrato:** um rack com 8 núcleos aguenta o SLA de 95 % sem ventilação extra?
3. **Calor:** quando é que os racks chegam a crítico? Os chillers chegam a tempo?
4. **Loja:** comprar CPUs Extreme salta a Fábrica de Chips cedo demais?
5. **Espaço:** o Cloud Gateway na Lua compensa a latência e o custo em FE?
6. **Recompensas das quests:** são úteis no momento em que se recebem?

Os valores mudam-se em `packs/<pack>/overrides/config/datacenter-common.toml` (explicados na [wiki do mod](https://github.com/DarkGooden/datacenter/blob/main/docs/wiki/Configuracao.md)) e as quests no `quests.py`.

## A seguir

- Jogar os dois packs e afinar com a lista acima.
- Publicar no Modrinth, depois de o Advanced Datacenter estar lá.
