pessoa = {}
cadastro = []
continuar = ''
media = 0
while continuar != 'N':
    pessoa.clear()
    pessoa['Nome'] = input('Nome: ').capitalize()
    pessoa['Sexo'] = input('Sexo: [M/F] ').strip().upper()[0]
    if pessoa['Sexo'] not in 'MF':
        while pessoa['Sexo'] not in 'MF':
            print('ERROR! Por favor, digite apenas M ou F.')
            pessoa['Sexo'] = input('Sexo: [M/F] ').strip().upper()[0]
    pessoa['Idade'] = int(input('Idade: '))
    media += pessoa['Idade']
    cadastro.append(pessoa.copy())
    continuar = input('Quer continuar? [S/N] ').upper().strip()[0]
    if continuar not in 'SN':
        while continuar not in 'SN':
            print('ERROR! Por favor, digite apenas S ou N.')
            continuar = input('Quer continuar? [S/N] ').upper().strip()[0]
media = media/len(cadastro)
print('—' * 45)
print(f'A) Ao todo temos {len(cadastro)} cadastros.')
print(f'B) A média de idade é de {media:.2f} anos.')
print(f'C) As mulheres cadastradas foram ', end='')
for p in cadastro:
    if p['Sexo'] == 'F':
        print(f'{p['Nome']} ', end='')
print('<< ENCERRADO >>')
