# Playtest 3 do Uptime (modo simples)

17-18 de dezembro de 2026 · ClaudeBot via mcplay + /dcbot · Advanced Datacenter (código-fonte, 0.8.1) · CASUAL + SIMPLE

Continuação do mundo e do bot do playtest 2 (`start` com o pack `uptime`, sem `fresh`). O objetivo era verificar ao vivo as correções do playtest 2, que até agora só tinham sido testadas na simulação do CI. Não houve progressão nova nas quests.

## 1. Resumo

| # | Correção do playtest 2 | Resultado |
|---|---|---|
| 1 | Calor com equilíbrio | **Passa.** Cada carga estabiliza numa temperatura: 55,7 °C com 2 ventoinhas e a GPU a minerar, 52,8 °C sem minerar e 67,8 °C com 1 ventoinha. Nunca fica nos 20 °C nem chega a crítico |
| 2 | Falhas de SLA perdoadas | **Passa.** Contrato Basic novo: falha 1 → 0 depois de um ciclo limpo, e outra vez 1 → 0. Dois apagões curtos não cancelaram o contrato |
| 3 | Chiller em repouso | **Não verificado.** O chiller não tem água e o bot não consegue encher um balde: a única fonte de água a menos de 24 blocos está por baixo da roda de água |
| 4 | Create New Age com o dobro da energia | **Falha.** Com os ímanes no sítio certo, uma roda de água dá **3 FE/t**, e o máximo teórico é ~15 FE/t. O datacenter gasta ~80 FE/t. Além disso, a dica da quest manda pôr os ímanes "encostados", e assim a bobina dá 0 FE |
| 5a | Gestor de Stock com pedido parcial | **Passa, com um bug novo.** Com cobre para 32 fios e um alvo de 80, pediu 31 e fez 32. A seguir criou uma 2.ª tarefa (4 execuções) que nunca corre |
| 5b | Fornecedor de Padrões numa fornalha vanilla | **Passa.** O pedregulho entrou na entrada da fornalha; 8 de pedra feitos e recolhidos |
| 6 | Quests novas ("No Break", dicas) | **Em parte.** "No Break" faz-se (o Banco de Baterias custa 8 estanho, 27 redstone, 4 ferro e 1 cobre) e a autonomia anunciada confirma-se (~21 min a 80 FE/t). Mas o banco só alimenta a rede se um cabo de energia chegar ao controlador, e a quest não o diz. A dica da bobina está errada (ver 4) |

**Os 3 maiores problemas novos:**

1. **A bobina do Create New Age é inútil como energia do datacenter**, e a quest ensina a montá-la mal (secção 3).
2. **O Gestor de Stock deixa uma tarefa pendurada** quando os materiais não chegam: o pedido parcial conta materiais que a 1.ª tarefa já vai gastar.
3. **O Banco de Baterias e os geradores encostados ao controlador:** num layout normal (geradores colados ao controlador, como no playtest 2), o banco carrega mas não descarrega para o controlador. Houve um apagão com 767 415 FE no banco.

## 2. Percurso e medições

O bot começou em 24 065 blocos de viagem e 46 755 work ticks, e acabou em 25 586 blocos e 184 010 work ticks. O salto de ~133 000 work ticks é um artefacto do meu script de mineração (num ciclo, partiu blocos longe da base) e não conta como esforço de jogador. Gametime: 404 294 → ~575 000.

### 2.1 Calor (rack 8 70 5: 4 servidores, 2 CPUs Pro, 2 básicos, 1 GPU, 4 RAM)

| Situação | Temperatura | Como |
|---|---|---|
| Ao carregar o mundo | 33,4 → 36,2 → 54,7 °C | a subir, `data get block 8 70 5 temperature` |
| 2 ventoinhas, GPU a minerar (quota 4 = 100 %) | **55,53 → 55,65 °C** (estável) | +30 s, +60 s |
| 2 ventoinhas, quota 0 % | **52,84 °C** (estável: 52,8437595 → 52,8437500 após 3600 ticks) | `/datacenter crypto 9 70 3 share 0` |
| 1 ventoinha (o bot partiu a de 9 70 5) | **67,77 °C** depois de 3600 ticks | depois o carvão acabou e o rack arrefeceu para 20,2 °C (servidores sem energia) |
| 2 ventoinhas, contrato Basic ativo | 54,3 °C; 58,9 °C no fim | — |

A fórmula da config bate certo: 20 + 50 × calor / (0,06 + 2 × 0,05) dá 55,7 °C com ~0,114 °C/tick de calor. O marco 4 ("rack que não passe de morno") já não é trivial: com 1 ventoinha chega aos 68 °C.

`/datacenter crypto 9 70 3 share 100` respondeu `Not done` porque a quota já estava no máximo (`miningShare: 4`). A mensagem não diz porquê.

### 2.2 Falhas de SLA

O contrato Business do playtest 2 entrou neste playtest com `breaches: 2`. Durante um sprint, o carvão acabou (o 2.º gerador, 6 70 5, estava vazio desde o playtest 2). O ciclo seguinte falhou e o contrato foi **cancelado**: `{owed: 12, billed: 48L, last: 875, breaches: 3, cancelled: 1b}`. Está certo pelas regras: 3 falhas, sem nenhum ciclo limpo pelo meio para perdoar.

Para testar o perdão, fiz um **contrato Basic novo**: papel + pena (galinha, `/summon`) + saco de tinta (lula, `/summon`) + esmeralda da rede.

| Ciclo | Uptime | Falhas | Faturado | Nota |
|---|---|---|---|---|
| 1 | 77,2 % (`last: 772`) | **1** | 3 | só 1 gerador com carvão; ~80 FE/t de carga contra 60 FE/t |
| 2 | 95,9 % (`last: 959`) | **0** | 9 | 2.º gerador abastecido a meio |
| 3 | 92,5 % (`last: 925`) | **1** | 12 | apagão provocado: o bot tirou o carvão dos 2 geradores durante ~80 s |
| 4 | 100 % (`last: 1000`) | **0** | 18 | — |
| 5 | 100 % | 0 | 24 | — |
| 6 | 81,9 % (`last: 819`) | **1** | 27 | apagão com o Banco de Baterias cheio mas sem cabo até ao controlador (secção 3) |

JSON do ciclo 4: `{"datacenter:contract": {seconds: 63, billed: 18L, last: 1000, up: 63}}`. A chave `breaches` desaparece quando volta a 0.

### 2.3 Energia

- **Carga medida:** 79,6 FE/t (o banco desceu de 532 800 para 293 925 FE em 3000 ticks, sozinho a alimentar a rede). São 4 servidores, a GPU sem minerar e o contrato Basic.
- **Carvão:** a 80 FE/t, 1 carvão (96 000 FE) dura ~1200 ticks, ou seja, ~60 carvões por hora real. Minei 111 + 27 carvões neste playtest.
- **Buffers:** controlador 200 000 FE + 50 000 FE por gerador. Sem carvão, a rede aguenta ~3700 ticks (~3 min) antes de falhar.
- **Banco de Baterias:** carregou a ~47 FE/t de excedente (162 575 FE em 2400 ticks) e descarregou 79,6 FE/t. Cheio (2 M FE) dá ~25 000 ticks ≈ **21 min**, por isso a quest ("mais de 10 minutos") está certa.

### 2.4 Create New Age (bobina 15 73 12, escovas 14 73 12, roda de água 16 73 12)

| Montagem | Rede cinética | `lastOutput` das escovas |
|---|---|---|
| Ímanes encostados à bobina (15 73 11, 15 73 13, 15 72 12, 15 74 12), como no playtest 2 | 224/256 SU | **0** |
| Ímanes a 2 blocos (15 71 12, 15 73 10, 15 73 14, 15 74 14), com a millstone ligada | **288/256 SU (sobrecarga)** | 0 |
| Igual, sem a millstone | 256/256 SU | **3 FE/t** |

Pelo código descompilado do Create New Age 1.2.0 (`GeneratorCoilBlockEntity`), os ímanes só contam num **anel a 2 blocos do eixo** (12 posições: `up(2)`, `left(2)`, ... com ±1 de lado). A energia é `(stress dos ímanes) × |rpm| × suToEnergy`. Com uma roda de água (8 rpm, 256 SU) e a bobina a consumir 24 SU/rpm, só sobram ~64 SU para os ímanes: dá **~3,75 FE/t** a 8 rpm e, no limite (rpm baixo e muitos ímanes), ~15 FE/t por roda. Com `suToEnergy = 0.0586` são precisas **6 a 25 rodas** para substituir 1 gerador a carvão.

### 2.5 Autocrafting

- **Gestor de Stock** (12 70 5, fios de cobre): o alvo passou de 16 para 80 (botão 102 = +64, como no ecrã). A rede tinha 18 fios e 16 lingotes de cobre. Tarefa 1: `{amount: 31L, total: 16, steps: [{runs: 15}]}`, e os fios ficaram em **50** (+32, todo o cobre usado). Logo a seguir apareceu a tarefa 2, `{amount: 7L, total: 4, dispatched: 0, idle: 3349, ...}`, que nunca corre porque já não há cobre. Cancelei-a no fim com `/datacenter cancel 6 70 4`.
- **Fornecedor de Padrões numa fornalha:** mudei o fornecedor para 10 70 5, virado para uma fornalha nova em 11 70 5, com o padrão pedregulho → pedra do playtest 2. `/datacenter craft 6 70 4 minecraft:stone 8` deu `Crafting 8 × Stone (1 steps)`. A fornalha ficou com `[{count: 7, Slot: 0b, id: "minecraft:cobblestone"}, {count: 2, Slot: 1b, id: "minecraft:coal"}]`, ou seja, o pedregulho entrou na entrada. A tarefa acabou com `RecipesUsed: {"minecraft:stone": 8}`. No fim voltei a pôr o fornecedor em 11 70 5, virado para a Wiremill, com os dois padrões.

## 3. Problemas novos

### Pack (receitas, quests, config, equilíbrio)

| Gravidade | Problema | Sugestão |
|---|---|---|
| Alta | **A dica da quest da bobina está errada:** "só gera com **ímanes** encostados". Encostados dão 0 FE; têm de estar num anel a 2 blocos do eixo, com 1 bloco de intervalo. Foi assim que o playtest 2 falhou | "Põe os ímanes à volta da bobina, a 2 blocos do eixo (com 1 bloco livre entre eles e a bobina)" |
| Alta | **O Create New Age não chega para o datacenter:** 3 FE/t por roda de água, ~15 FE/t no máximo teórico, contra 60-120 FE/t de carga. Dobrar o `suToEnergy` não muda nada na prática | Subir o `suToEnergy` para ~0,25-0,5, ou apresentar o cap. 5 como "várias rodas / vapor" e pedir na quest uma bobina com 8+ ímanes e um motor a vapor |
| Média | **A quest "No Break" não diz como ligar o banco.** Com os geradores colados ao controlador (o layout mais óbvio), o banco carrega pelos geradores mas não alcança o controlador e fica parado durante o apagão: 767 415 FE no banco, controlador a 35 FE e `up: 756/958` | Acrescentar: "liga o banco ao **controlador** com cabos de energia" (ou fazer o banco alimentar também o que os geradores alimentam) |
| Baixa | O 2.º gerador do playtest 2 estava vazio e não liga às mesmas coisas que o 1.º. Não há nenhum aviso de "gerador sem combustível" | Info; um aviso no NOC ou no Jade ajudava |

### Mod (Advanced Datacenter)

| Gravidade | Problema | Sugestão |
|---|---|---|
| Média | **O Gestor de Stock cria uma tarefa que nunca corre.** Logo depois de um pedido que gasta o cobre todo, o pedido parcial (metade, depois um quarto…) ainda "cabe" porque o planeador conta o cobre que a 1.ª tarefa vai gastar. Resultado: `{amount: 7L, total: 4, dispatched: 0, idle: 3349}` para sempre, e ocupa um dos `MAX_JOBS` | No planeamento, descontar o que as tarefas em curso já reservaram, ou cancelar uma tarefa parada há mais de N s sem materiais |
| Baixa | **O Banco de Baterias não alimenta um controlador que só toca nos geradores.** O `PowerGrid` não atravessa os geradores, e isso é coerente com o código. Mas o jogador vê o banco cheio e a rede a falhar, sem explicação | Mostrar "sem consumidores" no ecrã ou no Jade do banco |
| Baixa | `/datacenter crypto ... share 100` com a quota já no máximo responde "Not done", sem motivo | "Já está a 100 %" |
| Info | O chiller sem água fica com 50 000 FE e não muda; com o rack a 55 °C não deu para ver se gasta FE "a seco" | Testar com água no próximo playtest |

## 4. Equilíbrio

| Medida | Playtest 3 | Playtest 2 |
|---|---|---|
| Carga da rede (4 servidores + contrato, GPU parada) | **79,6 FE/t** (medida pelo banco) | ~57-121 FE/t (estimada pelo carvão) |
| Carvão por hora real | ~60 | 45-110 |
| Autonomia só com buffers (controlador + 2 geradores) | ~3700 ticks | ~1650 ticks (só o controlador) |
| Banco de Baterias cheio | ~21 min a 80 FE/t | — |
| Bobina + roda de água | 3 FE/t | 0 FE/t |
| Basic com 1 apagão por hora | paga 15/h (6 + 3 + 6), 0 cancelamentos | 15/h, mas cancelado à 3.ª falha |
| Calor do rack (carga real, 2 ventoinhas) | 52-59 °C estável | 20,0 °C sempre |

A correção do calor tornou o arrefecimento interessante: as ventoinhas e o chiller passam a fazer diferença. Com o perdão de falhas, um apagão custa metade do pagamento de um ciclo e já não custa o cliente. O Banco de Baterias resolve o problema principal do playtest 2 (o carvão a acabar), desde que esteja bem ligado.

## 5. Quests

| Quest | Possível? | Comentário |
|---|---|---|
| Garagem: "parts" (pede `os_compute`) e terminal | Sim | Bate certo com o que o terminal precisa |
| Garagem: cooling ("cada carga estabiliza numa temperatura") | Sim | Confirmado: 52-68 °C conforme as ventoinhas |
| Startup: billing ("esmeraldas nas montanhas") e contracts ("saco de tinta de lulas", "um ciclo limpo apaga uma falha") | Sim | As dicas estão certas e chegam. Lula e galinha com `/summon` (secção 7) |
| Startup: crypto ("quota começa a 0 %") | Sim | Este mundo já estava a 100 % |
| Startup: **No Break** (Banco de Baterias) | Sim, mas engana | A receita faz-se (estanho, redstone em profundidade, cobre). Falta dizer que o banco tem de chegar ao controlador por cabo |
| Energia: bobina ("ímanes encostados") | **Engana** | Encostados = 0 FE. Mesmo bem montada, dá 3 FE/t por roda |

## 6. Bot e MCP

- **O balde não enche na fonte por baixo da roda de água** (16 72 11, a única fonte a menos de 24 blocos): `{"result":"FAIL","holding":"minecraft:bucket*2","state":"minecraft:water[level=0]"}`, de 2 posições. Deve ser a caixa de colisão da roda. Foi por isso que não testei o chiller.
- **`take minecraft:emerald 1` tirou 64.** O count de `take` parece ser ignorado.
- **`extract` numa Consola de Faturação** diz "that block gives no items". Tirei os contratos pelo ecrã (`use` + `click … quick_move`), que funciona.
- **Os chunks só carregam à volta do bot:** enquanto o bot minerava a 50 blocos, os contratos e os geradores pararam (os segundos do contrato não avançaram). Para o teste isto até ajudou, mas mostra que o datacenter "pára" quando o jogador se afasta.
- Escrevi um script de mineração (RCON → `dcbot scan/break/goto`, escada 1×2) para o carvão, o cobre e a redstone. Ficou fora do repositório.

## 7. Comandos e summons (transparência)

- `/summon minecraft:chicken 6 70 0`: o bot matou-a; 1 pena para o contrato.
- `/summon minecraft:squid 16 72 11` (na água da roda): o bot matou-a; 3 sacos de tinta.
- `/datacenter crypto 9 70 3 share 100` (Not done) e `share 0`: botão da consola.
- `/datacenter craft 6 70 4 minecraft:stone 8`: botão de pedir no terminal.
- `/datacenter cancel 6 70 4`: cancelar a tarefa pendurada do Gestor de Stock.
- `/tick sprint` para passar os ciclos de 1200 s; `/data get block`, `/time query` e `execute if block` (procurar geradores e fontes de água) só para inspeção.
- **Mudanças na base feitas pelo bot:** os ímanes passaram para o anel a 2 blocos (com 2 vidros de apoio em 15 71-72 14). A millstone foi partida e ficou no chão no fundo do poço, a 3 -37 -3, porque a deixei cair por engano. Há cabos de energia novos em 4-6 70 3-6, a ligar os geradores e o banco ao controlador. O Banco de Baterias está em 7 70 7 e a fornalha nova voltou para o inventário. Os contratos cancelados saíram da consola, e o Business ficou no chão. O alvo do Gestor de Stock voltou a 16.
