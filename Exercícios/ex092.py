from datetime import datetime
pessoa = {}
pessoa['Nome'] = input('Nome: ')
nasc = int(input('Data de Nascimento: '))
pessoa['Idade'] = datetime.now().year - nasc
pessoa['CTPS'] = int(input('Carteira de Trabalho (0 não tem): '))
if pessoa['CTPS'] != 0:
    pessoa['Contratação'] = int(input('Ano de Contratação: '))
    pessoa['Salário'] = float(input('Salário: R$'))
    pessoa['Aposentadoria'] = pessoa['Idade'] - ((pessoa['Contratação'] + 35) - datetime.now().year)
print('—' * 35)
for k, v in pessoa.items():
    print(f' — {k} tem o valor {v}.')
