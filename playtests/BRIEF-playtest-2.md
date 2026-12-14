# Playtest 2: do primeiro rack até ao fim do pack

Este documento é para a sessão do Claude que vai jogar. Lê-o todo antes de começar.

## Contexto

O **playtest 1** (`playtest-uptime-2026-12-14.pdf`, nesta pasta) jogou o **Uptime** (modo SIMPLE) do zero até ao primeiro rack com um servidor ligado. Gastou cerca de 2800 blocos de viagem.

Os bloqueios que encontrou já foram corrigidos:

- **Fibra com cobre**: vidro, linha e lingotes de cobre, em vez de prismarine. Rende 4.
- **Cabo de energia com lã**: aceita lã em vez de alga seca.
- **Circuit board com cobre**: cobre em vez de quartzo. Rende 1.
- **CPU de 8 núcleos com ametista**: fragmentos de ametista em vez de quartzo.
- **Rack**: aceita qualquer `#c:plates/iron`, ou seja, a iron sheet do Create ou a placa de ferro do mod.

O servidor de jogo corre o mod a partir do código, por isso estas receitas já estão ativas. Confirma-o: o log do KubeJS diz `0/4 early recipes added`, porque o mod já as tem.

## Objetivo

Continua o mesmo mundo e o mesmo bot. Usa `start` com `pack: "uptime"` e **sem** `fresh`. O bot tem o inventário e o rack do playtest 1.

Joga o mais longe que conseguires na ordem das quests do pack (ver `../quests.py`, função de cada capítulo). Cada marco abaixo é um ponto de controlo: quando chegares a um, anota o tempo, a viagem (`travelled`), os `workTicks` e o que custou.

### Marcos

**Capítulo 1 · Garagem (acabar)**
1. **Fibra** com a receita de cobre. Liga o rack ao controlador por fibra, não por contacto.
2. **Cabo de energia** com lã. Faz 8, para a quest `power`.
3. **Disco de dados** no servidor e **Terminal**: guardar itens e voltar a tirá-los.
4. **Arrefecimento**: ventoinhas e um rack que não passa de quente com carga.

**Capítulo 2 · Startup**

5. **Consola de faturação** e um **contrato Basic** a pagar. Deixa-o correr e mede o que rende numa hora de jogo (podes usar `/tick sprint`).
6. **Storage Array** com redundância, **Import/Export Bus**, **Stock Keeper**.
7. **Autocrafting**: um pedido real pelo terminal (ou `/datacenter craft`) e um **Processing Pattern** numa máquina.
8. **Consola Cripto**: minerar o primeiro **DataCoin** com uma GPU.
9. **Contrato Business**.

**Capítulo 3 · Fábrica de Chips** (opcional no SIMPLE, mas testa-a)

10. Silício metalúrgico (Forno de Arco), wafers (Puxador de Cristais), litografia com sala limpa, Chip Tester e binning. Chegar a um **CPU de 64 núcleos** (`cpu_extreme`) feito na fábrica é o topo.

**Capítulo 4 · Hyperscaler**

11. Chiller, corredores quente e frio com painéis de contenção, tanque de imersão.
12. Biblioteca de fitas, consola SAN (mapear LUNs), SO hipervisor, ecrã NOC.
13. Um computador do CC:Tweaked a vigiar a rede.
14. Contratos de armazenamento, de picos (Burst) e **Enterprise**.

**Capítulo 5 · Energia**

15. Create (roda de água → bobina geradora do Create New Age → motor a vapor) e Powah (Furnator, solar, reator, células). Um datacenter alimentado sem carvão.

**Capítulo 6 · Espaço** (se ainda houver fôlego)

16. Bancada da NASA, fato espacial, foguetão Tier 1, desh da Lua.

Se o Uptime acabar, faz uma segunda parte curta no **Uptime Advanced**: `stop`, depois `start` com `pack: "uptime-advanced"` e `fresh: true`. Esse pack está em modo HARDCORE e REALISTIC. Joga até ao primeiro rack e compara com o Uptime.

## Regras

- **Joga honestamente.** Só ages pelo `bot`: nada de `/give`, criativo ou `/setblock`. O `cmd` serve para inspecionar (`/datacenter ...`, `/time query`, `/data get`) e para deixar o tempo passar (`/tick sprint`, `wait`). Os comandos `/datacenter craft|crypto|cancel` contam como "carregar no botão" dos ecrãs que o bot não consegue clicar (terminal, SAN, consola cripto); diz no relatório sempre que os usares.
- **Não corrijas o pack nem o mod.** Os problemas de receitas, quests, equilíbrio ou bugs do mod vão para o relatório, com o JSON que os mostrou. Só podes corrigir o **bot** (`/dcbot`, `mcplay`) quando ele te impedir de fazer algo que um jogador conseguiria; anota cada correção.
- **Não faças commit nem push.** Deixa tudo no disco; o utilizador revê.
- **Quests:** o Heracles não segue o bot (um FakePlayer não "joga"). Para cada quest, confirma tu se as tarefas são possíveis e com que receitas, e anota se o texto da quest ajuda ou engana.

## Como jogar depressa

- Manda **várias ações por chamada** na ferramenta `bot`, uma por linha.
- Para minerar, um pequeno script node de RCON que repete *scan → partir o que está à frente → aproximar* funcionou bem no playtest 1 (um "vein"). Mantém-no longe de obsidiana, portais e da tua base.
- Usa `recipes <item>` antes de crafts compridos, como um jogador usaria o JEI.
- Um `stop`/`start` do `mcplay` recarrega alterações em Java. Uma ajuda nova do MCP só aparece depois de reiniciar a sessão do Claude.
- Guarda a base num sítio só (anota as coordenadas no relatório) para não perderes tempo a procurar blocos.
- Se ficares preso mais de ~30 minutos no mesmo passo, anota o bloqueio como "Alta", contorna-o (se for preciso, com um comando, dito no relatório) e segue para o marco seguinte.

## Relatório

Escreve `playtests/playtest-2-uptime-<data>.md` e um PDF com o mesmo conteúdo, no estilo do playtest 1. Secções:

1. **Resumo**: até onde chegaste, em quanto tempo, e as 3 coisas que mais travam.
2. **Percurso**: uma linha por marco, com o que foi preciso, a viagem, os `workTicks` e o tempo de jogo.
3. **Bloqueios e problemas**: tabela com Gravidade (Alta / Média / Baixa / Info), Problema e Sugestão. Separa os problemas do pack (receitas, quests, KubeJS) dos do mod.
4. **Equilíbrio**: o que rende um contrato Basic e um Business por hora, o DataCoin por hora com N GPUs, o FE/t que cada fase pede contra o que a energia disponível dá, e o calor de um rack cheio com e sem a refrigeração do capítulo 4. Compara com o `playtest.js` (`../test_boot.sh uptime --playtest`).
5. **Quests**: as que estão impossíveis, enganadoras ou na ordem errada.
6. **Receitas novas do playtest 1**: se a fibra com cobre, o cabo com lã, a board com cobre e o CPU com ametista resolveram o início ou se ainda há algo a puxar o jogador para longe.
7. **Bot e MCP**: o que corrigiste e o que ainda falta para jogar melhor.
8. **Uptime Advanced** (se jogaste): o que é diferente e o que bloqueia.
