00:28 arranque: a ligar o servidor com o mundo do playtest 3
00:30 servidor ligado; suToEnergy no servidor confirmado
00:31 energia: a medir a bobina com 1 roda a suToEnergy 0,25
00:31 energia: 1 roda dá 16 FE/t (antes 3) → ~5 rodas para 80 FE/t
00:31 take: a testar 'take' de 1 item no terminal
00:31 take: 'take emerald 1' tirou 1 (terminal 80→79) → passa
00:31 gestor de stock: a preparar cobre curto para o pedido parcial
00:34 gestor de stock: 6 lingotes → fios 50→62, tarefas uma de cada vez, nenhuma parada → passa
00:34 chiller: a procurar água longe da roda
00:36 chiller: a única fonte perto é a da roda (16 72 11); o balde enche, mas tirá-la pára a roda → reposta, roda de novo a 16 FE/t; a procurar lago mais longe
00:36 chiller: 3 baldes do rio (-67 62 89, a 115 blocos) → chiller com 3000 mB, ativo; a medir com racks quentes
00:37 chiller: rack a 20 °C (datacenter sem energia: carvão e banco a 0) → chiller passou a inativo e parou (FE e água iguais em 30 s) → repouso passa
00:37 chiller: a pôr tábuas nos geradores para medir com racks quentes
00:38 energia da base: rede offline (carvão e banco a 0, a bobina sozinha não chega); a fazer picareta de ferro e minerar carvão
00:39 energia da base: 4 carvões nos geradores, rede online; rack a aquecer (20,28 °C); chiller já gastou 32 mB
00:41 chiller: com carga, rack fica nos 20,30 °C e gasta ~2 mB/s de água (2906→2783 em 60 s) → funciona; mas o bloco diz active=false enquanto trabalha
00:41 banco de baterias: continua a 0 FE com excedente; só carrega depois de o controlador encher? a confirmar
00:43 carvão acabou: rede a 40 FE; chiller gastou ~20 000 FE do buffer a arrefecer um rack a 20,06 °C, e parou aos 20,01 °C → repouso passa
00:43 fim: servidor parado; a escrever o relatório
00:44 relatório escrito: playtests/playtest-4-uptime-2026-12-18.md
