import pprint

time = []
jogador = {}
pontuacao = []
while True:
    jogador['Nome'] = input('Nome do jogador: ').capitalize()
    partidas = int(input(f'Quantas partidas {jogador['Nome']} jogou? '))
    for c in range(0, partidas):
        pontuacao.append(int(input(f'Quantos gols na partida {c+1}? ')))
    jogador['Gols'] = pontuacao.copy()
    jogador['Total'] = sum(pontuacao)
    time.append(jogador.copy())
    pontuacao.clear()
    continuar = input('Quer continuar? [S/N] ').strip().upper()[0]
    if continuar not in 'SN':
        while continuar not in 'SN':
            print('ERROR! Por favor, digite apenas S ou N.')
            continuar = input('Quer continuar? [S/N] ').strip().upper()[0]
    elif continuar == 'N':
        break
print('—' * 60)
print(f'{'  Nome':<20}',f'{'Gols':<20}',f'{'Total':>4}')
print('—' * 60)
for c in range(0, len(time)):
    print(f' {c} {time[c]['Nome']:<16}', f'{str((time[c]['Gols'])):<20}', f'{time[c]['Total']:>4}')
print('—' * 60)
while True:
    dados = int(input('Mostrar dados de qual jogador? (999 para parar) '))
    if dados == 999:
        print('<< VOLTE SEMPRE >>')
        break
    if dados >= len(time):
        print(f'ERRO! Não existe jogador com o código {dados}!')
    else:
        print(f' —— LEVANTAMENTO DO JOGADOR {time[dados]['Nome']}')
        for i, g in enumerate(time[dados]['Gols']):
            print(f'Na partida {i+1} ele fez {g} gols.')
    print('—' * 60)
