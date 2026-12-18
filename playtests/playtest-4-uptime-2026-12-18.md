# Playtest 4 do Uptime (modo simples)

18 de dezembro de 2026 · ClaudeBot via mcplay + /dcbot · Advanced Datacenter (código-fonte, 0.8.1 com as correções do playtest 3) · CASUAL + SIMPLE

Continuação do mundo do playtest 3 (`start` com o pack `uptime`, sem `fresh`). O objetivo era verificar ao vivo as correções do playtest 3 e o que ficou por testar (o chiller em repouso). O progresso foi escrito em `progress-4.md` durante o teste. A config do servidor tinha `suToEnergy = 0.25` (confirmado em `test/uptime-play/config/create_new_age-server.toml`).

## 1. Resumo

| # | O que se verificou | Resultado |
|---|---|---|
| 1 | Chiller em repouso | **Passa.** Com o rack aquecido, o chiller trabalha e gasta ~2 mB/s de água. Com o rack a 20,01 °C, FE e água ficam iguais durante 30 s ou mais |
| 2 | Create New Age com `suToEnergy` 0,25 | **Melhor, mas ainda curto sozinho.** A mesma bobina com 1 roda dá **16 FE/t** (antes 3). Para os ~80 FE/t da base são precisas **~5 rodas** (ou ímanes melhores ou vapor) |
| 3 | Gestor de Stock: uma tarefa de cada vez | **Passa.** Com 6 lingotes de cobre e um alvo de 80 fios: tarefa de 7, depois outra para o resto, nunca duas ao mesmo tempo. Fios 50 → 62, todo o cobre usado, nenhuma tarefa parada |
| 4 | Bot: `take <item> 1` | **Passa.** `take minecraft:emerald 1` → `{"took":1}`; o terminal passou de 80 para 79 esmeraldas |
| 5 | Textos das quests | **Passa.** A bobina diz "anel a 2 blocos do eixo", que é a montagem que dá 16 FE/t. A "No Break" diz para ligar o banco ao controlador por cabo |

**Os 3 maiores problemas novos:**

1. **A base do playtest 3 estava em apagão quando o mundo abriu:** sem carvão, banco a 0 FE, controlador a 46 FE. Com a rede offline, o terminal não abre ("This terminal is not connected to an online network"), por isso as tábuas e a picareta que estavam na rede ficaram inacessíveis. Um jogador fica sem acesso às próprias coisas até arranjar combustível à mão.
2. **O Banco de Baterias não carregou com excedente:** durante ~2,5 min com carvão, o controlador subiu de 46 para 50 755 FE, mas o banco ficou em 0 FE. Parece que o banco só recebe o que sobra depois de o controlador (200 000 FE) encher. Assim, numa base pequena o banco quase nunca carrega.
3. **Água para o chiller:** a única fonte perto da base é a que move a roda de água. O balde enche nela, mas a roda pára (escovas `Speed: 0.0, lastOutput: 0`) até a água voltar ao sítio. A fonte mais próxima a seguir é um rio a 115 blocos.

## 2. Percurso e medições

O bot começou em 25 586 blocos de viagem e 184 010 work ticks e acabou em ~26 290 blocos e ~184 380 work ticks. Quase toda a distância foi a procura de água (ida e volta ao rio).

### 2.1 Create New Age (bobina 15 73 12, escovas 14 73 12, roda 16 73 12)

| Momento | Escovas |
|---|---|
| Ao abrir o mundo | `Speed: -8.0f, lastOutput: 16` (rede 256/256 SU) |
| Sem a fonte de água da roda | `Speed: 0.0f, lastOutput: 0` |
| Com a fonte reposta em 16 72 11 | `lastOutput: 16` outra vez |

16 FE/t por roda contra ~80 FE/t de carga: ~5 rodas. Sozinha, a bobina não chegou para manter o controlador ligado (46 → 40 FE em apagão, com a bobina a dar 16 FE/t).

### 2.2 Chiller (9 70 7)

Água: 3 baldes de um rio em -67 62 89 (encontrado com `locate biome #minecraft:is_river`, a 115 blocos). Usados com o balde no chiller: `water: 3000`.

| Situação | Rack 8 70 5 | Chiller |
|---|---|---|
| Base em apagão (rack frio) | 20,0 °C | 30 s: `energy 49680 → 49680`, `water 2999 → 2999` (**repouso**) |
| 4 carvões nos geradores, rede online | 20,28 → 20,30 °C (estável) | água 2967 → 2906 (30 s) → 2783 (60 s): **~2 mB/s** |
| Carvão acabou, rack a arrefecer | 20,06 °C | buffer 50 000 → 30 160 FE, água → 2662 |
| Rack a 20,01 °C | 20,01 °C | 30 s sem mudança (**repouso**) |

Com o chiller, o rack fica nos 20,3 °C; sem ele, a mesma carga dava 55,7 °C no playtest 3. Pelo código (`ChillerBlockEntity`), uma **fonte de água encostada ao chiller enche-o sozinha** (1000 mB por segundo), o que dava água infinita com um só balde. Nenhuma quest o diz.

### 2.3 Gestor de Stock (12 70 5, fios de cobre)

Fundi 6 cobre bruto na fornalha 5 70 7 (com tábuas como combustível) e guardei os 6 lingotes. O alvo passou de 16 para 80 (botão 102). Tarefa 1: `{amount: 7L, total: 4, steps: [{runs: 2}]}`. Quando acabou, apareceu outra para o resto. Depois de 100 s: `jobs: []`, fios 50 → 62, nenhum lingote na rede.

### 2.4 Energia para o teste

Com a rede offline, fiz uma mesa de crafting (2 troncos de acácia) e uma picareta de ferro (com os lingotes do inventário), e minerei 4 carvões em -13 54 10. 2 carvões em cada gerador (6 70 5 e 5 70 4) deram ~2,5 min de rede ligada.

## 3. Problemas novos

### Pack (quests, equilíbrio)

| Gravidade | Problema | Sugestão |
|---|---|---|
| Média | O Create New Age continua a não chegar com 1 roda (16 FE/t contra ~80) | Na quest da bobina, dizer "cerca de 5 rodas por gerador a carvão", ou subir o `suToEnergy` para 0,5 |
| Média | A água para o chiller é difícil: a única fonte perto da base é a da roda | Dizer na quest do chiller que um bloco de água encostado o enche sozinho (2 baldes fazem uma fonte infinita) |

### Mod

| Gravidade | Problema | Sugestão |
|---|---|---|
| Média | O Banco de Baterias não carrega enquanto o controlador não estiver cheio (0 FE durante 2,5 min de excedente) | Dividir o excedente, ou carregar os bancos antes de encher o buffer do controlador |
| Média | Com a rede offline, o terminal não deixa tirar nada. Numa base em apagão, as ferramentas e o combustível guardados ficam presos | Permitir tirar itens sem energia (mais lento), ou avisar na quest "No Break" |
| Baixa | O chiller com o rack a 20,3 °C passa de `active=false` a `true` a cada tick (o rack oscila à volta do limiar). Em 4 leituras estava sempre `false` enquanto gastava água | Usar uma margem (por exemplo, só parar abaixo de 20,05 °C e só arrancar acima de 20,5 °C) |
| Baixa | O chiller gastou ~20 000 FE do buffer a arrefecer um rack sem energia que estava a 20,06 °C | A mesma margem resolve |

### Bot

| Problema | Nota |
|---|---|
| `place x y z minecraft:water_bucket <dir>` falha com `PASS` | O balde só funciona com `use` num bloco sólido, e a água vai para a face virada para o bot. Para repor a fonte em 16 72 11 tive de ir para 16 71 13 e usar 16 72 10 |
| `goto` para um ponto debaixo de terra leva o bot à superfície | Para chegar ao carvão a y=54 tive de cavar um poço com `break` |

## 4. Summons

Nenhum.

## 5. Estado em que fica o mundo

- O rack 8 70 5 e o resto da base estão em **apagão** (sem carvão, banco a 0 FE).
- Chiller com 2662 mB de água.
- Mesa de crafting nova em 5 69 1 e um poço em -13 70..54 10.
- Fonte de água da roda reposta em 16 72 11 (a roda está a 16 FE/t).
- O terminal tem 79 esmeraldas (o bot tem 64 no inventário). As tábuas ficaram na rede.
