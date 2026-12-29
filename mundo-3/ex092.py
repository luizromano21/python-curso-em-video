# Crie um programa que leia nome, ano de nascimento e carteira de trabalho e cadastre-os
# (com idade) em um dicionário, se por acaso a CTPS for diferente de ZERO, o dicionário
# receberá também o ano de contratação e o salário. Calcule e acrescente, além da idade,
# com quantos anos a pessoa vai se aposentar.

from datetime import date 

registro = {}

registro['nome'] = input('Nome: ')
ano_nasc = int(input('Ano de nascimento: '))
registro['idade'] = date.today().year - ano_nasc
registro['CTPS'] = int(input('Número da Carteira de Trabalho: '))

if registro['CTPS'] != 0:
    registro['contratação'] = int(input('Ano de contratação: '))
    registro['salário'] = float(input('Salário: R$'))
    registro['aposentadoria'] = registro['contratação'] + 35 - ano_nasc

print('-' * 20)
for chave, valor in registro.items():
    if chave == 'salário':
        print(f'{chave.capitalize()}: R${valor:.2f}')
    else:
        print(f'{chave.capitalize()}: {valor}')
print('-' * 20)
