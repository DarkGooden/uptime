# Uptime e Uptime Advanced

Dois modpacks para **Minecraft 1.21.1 / NeoForge** construídos à volta do [Advanced Datacenter](https://github.com/DarkGooden/datacenter).

| | **Uptime** | **Uptime Advanced** |
|---|---|---|
| Estilo | Descontraído: constrói bonito, nada se perde | Hardcore: racks que queimam, discos que corrompem, clientes que saem |
| Datacenter | `CASUAL`, receitas `SIMPLE` | `HARDCORE`, receitas `REALISTIC` (cadeia de chips completa), clientes saem à 2.ª falha |
| Energia | Create (+ New Age), Powah, Solar Flux | Mekanism + Generators, Extreme Reactors, Immersive Engineering |
| Indústria | Create | Mekanism, Immersive Engineering, Modern Industrialization, Oritech |
| Logística | Pipez | XNet |
| Integração (KubeJS) | Racks com chapas de ferro do Create, controlador com um tubo eletrónico | Aço de qualquer mod nos racks e no controlador; circuitos do Mekanism no controlador e na Consola Cripto; núcleo de teletransporte no Gateway Cloud |
| Loja do DataCoin | Componentes, latão, aço energizado | Componentes, circuitos finais e polónio do Mekanism |
| Em ambos | CC: Tweaked + Advanced Peripherals, Ad Astra, Storage Drawers, Sophisticated Backpacks, JEI, Jade, quests (Heracles), Sodium + Iris | |

A lista completa e as versões estão em `packs/<pack>/MODS.md`.

## Construir

Requer Python 3 com `requests`.

```bash
python build.py               # dist/Uptime-<v>.mrpack e dist/Uptime-Advanced-<v>.mrpack
python build.py uptime        # só um pack
```

O `build.py` vai buscar ao Modrinth a versão NeoForge 1.21.1 mais recente de cada mod, junta as dependências obrigatórias e gera o `.mrpack`. Abre-o no **Modrinth App**, no **Prism Launcher** ou no **ATLauncher**.

O Advanced Datacenter ainda não está no Modrinth, por isso o jar (`../datacenter/build/libs`) vai dentro do pack, em `overrides/mods`. Quando estiver publicado no Modrinth, basta pô-lo na lista `mods` do `pack.json`, porque o Modrinth não aceita packs com jars externos.

## Testar

```bash
JAVA_HOME=<jdk21> ./test_boot.sh uptime            # ou uptime-advanced
```

Este script descarrega os mods do servidor para `test/<pack>` e arranca um servidor dedicado através do ambiente de desenvolvimento do Advanced Datacenter (`./gradlew runServer -PserverDir=...`). Depois mostra o resultado (`BOOT OK`), os erros e o log do KubeJS.

## Estrutura

- `packs/<pack>/pack.json`: nome, versão, NeoForge e lista de mods (slugs do Modrinth).
- `packs/<pack>/overrides/`: configs (`config/datacenter-common.toml`) e scripts (`kubejs/`).
- `shared/`: ficheiros comuns aos dois packs.

## A seguir

- **Quests** (Heracles) com os capítulos: Garagem → Startup → Fábrica de chips → Hyperscaler → Energia a sério → Espaço → Fim de jogo.
- Mais integração com KubeJS (no Advanced: chips do datacenter nas máquinas de fim de jogo de outros mods).
- Testar a jogar e afinar o equilíbrio.
