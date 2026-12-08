from random import randint
from time import sleep
numeros = []
print('—' * 35)
print(f'{"JOGA NA MEGA SENA":^35}')
print('—' * 35)
jogos = int(input('Quantos jogos deseja sortear? '))
print(f'{f' SORTEANDO {jogos} JOGOS ':—^35}')
for c in range(0, jogos):
    while len(numeros) < 6:
        random = (randint(1,60))
        if random not in numeros:
            numeros.append(random)
    print(f'Jogo {c+1}: {numeros}')
    numeros.clear()
    sleep(1)
print(f'{"BOA SORTE!":-^35}')
