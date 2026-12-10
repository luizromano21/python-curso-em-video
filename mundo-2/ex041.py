# A confederação nacional de natação precisa de um programa que leia o ano de nascimento de um atleta
# e mostre sua categoria, de acordo com a idade:
# - Até 9 anos: MIRIM
# - Até 14 anos: INFANTIL
# - Até 19 anos: JUNIOR
# - Até 25 anos: SÊNIOR
# - Acima: Master

from datetime import date

atual = date.today().year
nascimento = int(input('Digite o ano de nascimento do atleta: '))
idade = atual - nascimento

if idade <= 9:
    print(f'{idade} anos.\nCategoria: MIRIM')
elif idade <= 14:
    print(f'{idade} anos.\nCategoria: INFANTIL')
elif idade <= 19:
    print(f'{idade} anos.\nCategoria: JUNIOR')
elif idade <= 25:
    print(f'{idade} anos.\nCategoria: SÊNIOR')
else:
    print(f'{idade} anos.\nCategoria: MASTER')
