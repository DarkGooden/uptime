# Playtest 7 (Uptime Advanced): estado na pausa

23 de dezembro de 2026, ~01:25 → 03:00. Mundo novo, HARDCORE + REALISTIC. O registo minuto a minuto está em `progress-7.md`.

## Como retomar

```
export JAVA_HOME="C:/Program Files/Android/openjdk/jdk-21.0.8"
bash C:/Users/BrunoPacheco/AppData/Local/Temp/claude/s/299860102411/scratchpad/play_offline.sh uptime-advanced   # SEM --fresh, em segundo plano
source tools/mcplay/base7.env    # fornalhas, combustível, GATHER_KEEP, CHESTS desta base
```

Quando o scratchpad já não existir, o `play_offline.sh` é igual ao `play_server.sh`, mas copia os mods de `test/uptime-advanced/mods` em vez de os descarregar. O bot ficou gravado no **Nether, junto à fortaleza (112 73 288)**. O portal do Nether está em -10 93 4, e o do overworld em -9 94 58.

## Marcos

| Quest | Estado |
|---|---|
| welcome, osmium (16), hammer, bronze (20 do MI) | ✔ |
| ie_wires (16 bobinas, 4 conectores LV), windmill (moinho + dínamo) | ✔ |
| machines (britadeira, forno de ligas, prensa, trefiladora) | ✔ |
| infuser (infusor + 15 circuitos básicos) | ✔ |
| coke | falta: 27 tijolos ✔, mas só 1 bloco de coque (precisa de 16 coque de carvão) |
| steel | 10/32 aço do IE |
| circuits | 7/4 avançados ✔, faltam 2 de elite (liga reforçada = liga infundida + diamante) |
| power | gerador ✔; faltam os 8 cabos (precisa de 6 lã ou alga seca; tem 2 lã) |
| mi_steel | não começado: caldeira, triturador e compressor de bronze, forno de coque do MI, alto-forno a vapor |

## Base (chunks do spawn: x -32..15, z 16..63; spawn do mundo em 0 107 32)

- Faixa plana em z 51..57, y 95.
- Gerador a combustão em 3 95 55, que dá energia aos blocos ao lado:
  - forno de ligas: 3 95 54
  - britadeira: 3 95 56 (com 32 ferro bruto)
  - prensa: 2 95 55
  - trefiladora: 3 96 55
  - infusor metalúrgico: 4 95 55 (24 cobre a virar liga infundida; tanque de redstone)
- Martelo de forja do MI em 0 95 55 (botão 3 = pó). Mesa em 1 95 53.
- Fornalhas: 6 95 55 e de 7 a 13 96 55; o bot fica em 9 96 54.
- Baús: -1 95 53, -2 95 53, -3..-6 96 53. Ainda há baús antigos em -2/-3/-4 101 35 (72 tijolos, troncos) e 4 fornalhas antigas em 0..3 101 35.
- IE:
  - forno de coque em -20..-18 95..97 51..53 (frente -19 96 51), com 22 blocos de carvão
  - alto-forno 1 em -16..-14 (frente -14 96 51), com 60 ferro e 1 bloco de coque
  - alto-forno 2 em -11..-9 (frente -10 96 51), formado mas ainda sem nada
- Mina rica em 61 -21 50 (diamante, ouro, estanho, prata, urânio, níquel, chumbo). Há mais redstone em 40 -59 106 e -14 -53 -48. Lava a y-55 em 34 -55 -23 (já virou obsidiana).

## Inventário importante

- **Bot:** 10 aço, 56 ferro, 40 cobre, 7 circuitos avançados, 8 básicos, 20 diamantes, 6 baldes de creosoto, 184 lignite, 2 picaretas de diamante, martelo do IE.
- **Baús:**
  - redstone ~140, cobre bruto ~110, ferro bruto 46
  - 24 bronze do mod, 16 prata, 24 ouro, 30 estanho
  - 130 quartzo, 8 detritos antigos, 1 pérola de ender, 8 tintas, 64 argila, 67 areia
  - lã 2, linha 1, núcleo de máquina 1

## Achados

1. O **coque do IE 12.4** rende 16 carvão → 1 coque (5 min). O certo é usar blocos: 2 blocos de carvão → 1 bloco de coque (9 coque).
2. O forno de coque **para quando o tanque de creosoto enche**. É preciso tirar o creosoto com baldes, nos slots 2 e 3 do menu.
3. O alto-forno do IE só trabalha com o bot perto, apesar de estar nos chunks do spawn. O forno de coque, ao lado, trabalha sem o bot. Está por explicar.
4. O **bronze do MI** sai assim: bronze de qualquer mod → martelo de forja (pó) → fornalha. O bloco de bronze do MI pede 1 lingote do próprio MI.
5. A liga infundida do Mekanism 10.7 é **cobre** + redstone, e não ferro.
6. A cadeia do MI vai ser cara:
   - ~8 carcaças de bronze, a ~12 bronze cada
   - 37 blocos de tijolo de argila refratária, mais de 200 bolas de argila
7. O Reator Químico precisa de 2 suportes de poções, ou seja, varas de blaze. Os spawners não funcionam com o FakePlayer, por isso vai ser preciso `/summon` de blazes, como no playtest 6.

## Ferramentas (corrigidas e novas)

- `gather.js`:
  - deitava fora o netherrack e o magma que se estava a apanhar (perderam-se 100 netherrack e 20 magma)
  - agora o magma nunca é entulho e guarda 64 netherrack
  - nova variável `GATHER_KEEP`
- `smelt.js`: as fornalhas, o sítio e o combustível vêm agora do ambiente (`SMELT_FURNACES`, `SMELT_STAND`, `SMELT_FUEL`).
- Novas: `hunt.js` (caça mobs até ter N de um drop), `stash.js` (esvazia a mochila nos baús) e `base7.env`.
- Exceções até agora:
  - `/locate` para explorar (rio, portal em ruína, fortaleza)
  - leitura do `level.dat` para saber o spawn
  - `goto` com teleporte (a distância conta)
- Summons: nenhum até agora.

## Próximos passos

1. Fortaleza: varas de blaze (summon), glowstone, mais netherrack e magma.
2. Fazer o Reator Químico e a Montadora (com um crafter), o ácido sulfúrico (enxofre da britadeira), as placas de fibra de vidro e de cobre → placas de circuito.
3. Aço até 32, mais blocos de coque; os 16 coques de carvão da quest.
4. Liga reforçada → 2 circuitos de elite. Lã ou alga seca para os cabos. Depois a cadeia do MI.
5. Controlador, rack, servidor (Fábrica de Chips: forno de arco, crystal puller, litografia).
