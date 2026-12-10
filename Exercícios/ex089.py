from time import sleep
continuar = ''
lista = []
while continuar != 'N':
    nome = input('Nome: ').strip().capitalize()
    nota = float(input('Nota 1: '))
    nota2 = float(input('Nota 2: '))
    continuar = input('Quer continuar? [S/N] ').upper().strip()[0]
    media = (nota + nota2) / 2
    lista.append([nome, [nota,nota2], media])
print('—' * 30)
print(f'{'N°':<4}{'NOME':<10}{'MÉDIA':>8}')
print('—' * 30)
for c, j in enumerate(lista):
    print(f'{c:<4}{j[0]:<10}{j[2]:>7.1f}')
print('—' * 30)
while True:
    opc = int(input('Mostrar notas de qual aluno? (999 interrompe): '))
    if opc == 999:
        break
    elif opc <= len(lista) - 1:
        print(f'As notas de {lista[opc][0]} são {lista[opc][1]}.')
        print('—' * 30)
        sleep(1)
print(f'{' Finalizando... ':—^30}')
sleep(1.5)
print(f'{' VOLTE SEMPRE! ':—^30}')
