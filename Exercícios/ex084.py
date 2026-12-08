infPes = []
dados = []
maior = menor = 0
while True:
    infPes.append(input('Nome: '))
    infPes.append(float(input('Peso: ')))
    if len(dados) == 0:
        maior = menor = infPes[1]
    else:
        if maior < infPes[1]:
            maior = infPes[1]
        elif menor > infPes[1]:
            menor = infPes[1]
    dados.append(infPes[:])
    infPes.clear()
    opcao = input('Quer continuar? [S/N] ').upper().strip()[0]
    if opcao == 'N':
        break
print('—' * 55)
print(f'Ao todo você cadastrou {len(dados)} pessoas.')
print(f'O maior peso foi {maior}Kg. Peso de ', end='')
for p in dados:
    if p[1] == maior:
        print(f'{p[0]}')
print(f'O menor peso foi {menor}Kg. Peso de ', end='')
for p in dados:
    if p[1] == menor:
        print(f'{p[0]}')
