from time import sleep
from random import randint
from operator import itemgetter
jogo = {'jogador1' : randint(1, 6),
        'jogador2' : randint(1, 6),
        'jogador3' : randint(1, 6),
        'jogador4' : randint(1, 6)}
ranking = {}
print(f'{'- Valores sorteados -':^27} ')
for k, v in jogo.items():
    print(f'O {k} recebeu o dado {v}.')
    sleep(1)
ranking = sorted(jogo.items(), key=itemgetter(1), reverse=True)
print('—' * 35)
for c in range(0, len(ranking)):
    print(f'O {ranking[c][0]} está em {c+1}° lugar com {ranking[c][1]}.')
    sleep(1)
