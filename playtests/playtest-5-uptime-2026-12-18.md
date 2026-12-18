# Playtest 5 do Uptime (modo simples)

18 de dezembro de 2026 · ClaudeBot via mcplay + /dcbot · Advanced Datacenter 0.8.2 (código-fonte) · CASUAL + SIMPLE

Continuação do mundo do playtest 4 (`start` com o pack `uptime`, sem `fresh`). O objetivo era verificar ao vivo a 0.8.2: o banco de baterias com `gridReserve` 0,1, o chiller com margem (`chillerStart` 1,0 e `chillerStop` 0,1), o `place` do bot com um balde cheio, e as dicas novas das quests (fonte de água do chiller e aviso de apagão na "No Break"). O progresso foi escrito em `progress-5.md` durante o teste.

## 1. Resumo

| # | O que se verificou | Resultado |
|---|---|---|
| 1 | Banco de Baterias carrega antes de o controlador encher; segura o controlador nos 10 % | **Passa.** Com 3 geradores, o controlador fica nos 20 000 FE (10 % de 200 000) e o banco carrega: 4 645 → 22 220 FE em 600 ticks, depois até 63 860 FE. Sem carvão, o banco descarrega (`active=true`) e segura o controlador nos 20 000 e o chiller nos 5 000, até ficar vazio |
| 2 | Chiller com margem | **Passa com energia suficiente; falha sem ela.** Com 3 geradores, o chiller ficou `active=true` em todas as leituras (o rack sob carga aquece ~0,11 °C/tick, por isso nunca desce dos 20,1 °C e o chiller trabalha sempre). Com 2 geradores o chiller fica sem FE e liga/desliga pela energia, não pela temperatura (secção 3) |
| 3 | Bot despeja um balde (`place`) e fonte infinita da quest | **Passa.** `place 9 69 8 minecraft:water_bucket` → `water[level=0]`. Um buraco 3×1 debaixo do chiller com 2 baldes nas pontas: o do meio virou fonte e o chiller encheu sozinho (1 366 → 13 234 mB em ~10 s, depois 16 000) |
| 4 | Aviso de apagão na "No Break" | **Passa.** Com o controlador a 0 FE, `use 7 70 3` no terminal dá "This terminal is not connected to an online network" e não abre, como a quest avisa |

**Os 3 maiores problemas novos:**

1. **Com pouca geração, o controlador fica com tudo e o chiller fica sem FE:** os geradores enchem os consumidores até aos 10 % por ordem, não por partes iguais. Com 2 geradores (136 FE/t com a bobina) e o controlador abaixo dos 20 000 FE, o chiller ficou com 45 FE e o rack subiu de 20,4 para **33,6 °C** em ~5 s. Antes da 0.8.2 o `share` repartia por todos.
2. **O chiller perde a margem quando fica sem FE:** `running` é ao mesmo tempo "a trabalhar" e a memória da margem. Quando a energia do chiller cai abaixo de 80 FE, `running` passa a falso e o chiller só volta a arrancar acima dos 21 °C, mesmo com o rack a 20,5 °C. Com 2 geradores alternou entre `active=false` (110-140 FE) e `true` (40 FE) com o rack entre 20,3 e 20,5 °C.
3. **O banco descarrega muito mais depressa do que carrega:** a carregar, o excedente foi ~29 FE/t (196 FE/t de geração → consumo ~167 FE/t). A descarregar, o banco perdeu **~270-320 FE/t** (63 860 → 41 545 nos ~82 ticks depois do carvão acabar; 41 545 → 9 460 nos 100 ticks seguintes), com o controlador e o chiller sempre no mesmo valor. A diferença (~100-150 FE/t) não se explica pelo que vi: ou o consumo muda quando os geradores param, ou o banco alcança um consumidor que os geradores não alcançam (ver secção 3).

## 2. Percurso e medições

O bot começou em 26 286 blocos de viagem e 184 376 work ticks, e acabou em 26 868 blocos e 185 332 work ticks. Gametime: ~591 800 → ~615 000.

### 2.1 Estado inicial

A base estava em apagão desde o playtest 4: controlador 40 FE, banco 0, geradores vazios, rack 20,0 °C, chiller com 2 662 mB e 30 160 FE.

### 2.2 Carvão

Minerei 20 carvões num veio em -28 41 12 (túnel a partir de -17 50 17), e mais 8 depois. Fiz um **3.º gerador** (5 ferro, 2 cobre, fornalha, machine casing; cobre fundido na fornalha 5 70 7) e pus-o em 6 70 7, encostado ao cabo, porque com 2 geradores não sobrava energia para o banco.

### 2.3 Banco de Baterias (7 70 7) e controlador (6 70 4)

| Momento | Controlador | Banco | Chiller (FE) |
|---|---|---|---|
| 2 geradores, 30 s | 19 985 | 0 | 230 |
| 3 geradores, +20 s | 20 000 | 7 340 | 5 000 |
| +1200 ticks (sprint) | 20 000 | 46 415 | 5 000 |
| Sprint de 6000 ticks: carvão acaba | 30 | 0 | 40 |
| 1 carvão por gerador, +600 ticks | 20 000 | 4 645 | — |
| +600 ticks | 20 000 | 22 220 | — |
| +400 ticks (carvão acabou) | 10 050 | 0 | — |
| 2 carvões por gerador, +3000 ticks | 20 000 | 63 860 | — |
| +200 ticks (carvão acabou ~118 ticks depois) | 20 000 | 41 545 (`active=true`) | 5 000 |
| +100 ticks | 20 000 | 9 460 | — |
| depois | 13 325 → 5 825 → 50 | 0 | — |

O banco carrega com o controlador nos 10 % e segura-o nos 10 % ao descarregar: é o comportamento da 0.8.2. Com o excedente desta base (~30 FE/t), o banco não chega a ganhar muito: 64 k FE dão ~200 ticks de autonomia.

### 2.4 Chiller (9 70 7)

| Situação | Rack 8 70 5 | Chiller |
|---|---|---|
| 3 geradores, carga normal | 20,0 °C (4 leituras) | `active=true` em todas, 5 000 FE, água a descer |
| Apagão | 21,15 → 20,52 °C (a arrefecer sem energia) | `active=false`, 45 FE |
| 2 geradores, controlador a encher | 20,42 → 22,87 → 33,56 °C | `active=false`, 45 FE (sem energia) |
| Controlador nos 19 985 | 31,26 °C | `active=true`, 20 FE |
| Depois | 20,52 → 20,31 → 20,52 °C | `false` (140 FE), `false` (110 FE), `true` (40 FE) |

### 2.5 Água

2 baldes de água do rio em -67 62 90 (o primeiro bloco, -67 62 89, já tinha sido tirado). Buraco 3×1 em 9 69 6-8, debaixo do chiller. O 1.º `place` falhou com "not in sight: datacenter:chiller at 9 70 7 is in the way" (o bot estava em 8 70 8); a partir de 10 71 6 funcionou. O do meio (9 69 7) virou fonte em menos de 3 s.

## 3. Problemas novos

### Mod

| Gravidade | Problema | Sugestão |
|---|---|---|
| Média | **`topUp` reparte por ordem:** o primeiro consumidor (o controlador) fica com tudo até aos 10 %, e o chiller e as máquinas ficam sem nada. Com 2 geradores o rack chegou aos 33,6 °C com o chiller a 45 FE | No `topUp`, repartir por partes iguais com teto em cada um (como o `share`), ou dar a cada um uma fração do que falta |
| Média | **O chiller perde a margem quando fica sem FE:** `running` é falso sempre que falta energia, e a margem usa `running` como memória | Guardar a memória da margem num campo próprio (por exemplo `cooling`), separado do "tem energia para trabalhar este tick" |
| Média | **Descarga do banco mais rápida do que o consumo medido a carregar** (~270-320 FE/t contra ~167 FE/t) | Ver no código se o `scan` do banco (`fromBattery=true`) alcança um consumidor que os geradores não alcançam, por exemplo as escovas de carbono do Create New Age em 14 73 12 (ligadas por cabo) ou outra coisa que aceite FE e não o guarde. Mostrar a saída do banco no Jade/ecrã ajudava |
| Baixa | O `use` do bot com um balde vazio numa fonte feita por ele (9 69 6, a partir de 10 71 6) deu `FAIL`, embora no rio tenha funcionado | Ver o alcance/linha de vista do `use` com balde |

### Pack

| Gravidade | Problema | Sugestão |
|---|---|---|
| Baixa | `packs/uptime/overrides/config/datacenter-common.toml` não tem as configs novas (`gridReserve`, `chillerStart`, `chillerStop`); o servidor acrescentou-as com os valores por defeito | Acrescentar ao ficheiro do pack, para ficarem visíveis |
| Baixa | Com 2 geradores a base não tem excedente nenhum (o chiller sozinho gasta 80 FE/t). A quest "No Break" faz-se, mas o banco não carrega | Dizer na quest que o banco só carrega com geração a mais do que o consumo (por exemplo um 3.º gerador) |

## 4. Summons

Nenhum.

## 5. Estado do mundo

- 3.º gerador novo em 6 70 7.
- Buraco 3×1 com água em 9 69 6-8, debaixo do chiller (fonte infinita; o chiller fica sempre cheio).
- Túnel de mineração de -17 50 17 até -33 41 11.
- Base em apagão outra vez (carvão a acabar no fim).
