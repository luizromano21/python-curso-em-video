# Faça um programa que leia o ano de nascimento de um jovem e informe, de acordo com a sua idade:
# - Se ele ainda vai se alistar ao serviço militar.
# - Se é a hora de se alistar.
# - Se já passou do tempo de alistamento.
# Seu programa também deverá mostrar o tempo que falta ou que passou do prazo.

from datetime import date # permite que o programa consulte o calendário do computador (dia, mês e ano)

atual = date.today().year # adiciona a variável atual o ano atualizado.
nasc = int(input('Digite o ano de nascimento: '))
idade = atual - nasc
print(f'Quem nasceu em {nasc} tem {idade} anos em {atual}.')

if idade == 18:
    print('Você tem que se alistar IMEDIATAMENTE!')
elif idade < 18:
    diferenca = 18 - idade
    ano = atual + diferenca
    print(f'Ainda faltam {diferenca} anos para o alistamento.')
    print(f'Seu alistamento será em {ano}.')
elif idade > 18:
    diferenca = idade - 18
    ano = atual - diferenca
    print(f'Você já deveria ter se alistado há {diferenca} anos.')
    print(f'Seu alistamento foi em {ano}.')
