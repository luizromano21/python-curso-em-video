# Crie um programa que leia dois valores e mostre um menu na tela:
# [1] somar
# [2] multiplicar
# [3] maior
# [4] novos números
# [5] sair do programa
# Seu programa deverá realizar a operação solicitada em cada caso.

from time import sleep

menu = 0
v1 = int(input('Primeiro valor: '))
v2 = int(input('Segundo valor: '))

while menu != 5:
    menu = input(
        '\n[1] SOMAR\n'
        '[2] MULTIPLICAR\n'
        '[3] MAIOR\n'
        '[4] NOVOS NÚMEROS\n'
        '[5] SAIR DO PROGRAMA\n'
        'Qual a sua opção? → '
    ).strip()

    while menu not in ('1', '2', '3', '4', '5'):
        print('NÚMERO INVÁLIDO!')
        print('=-=' * 11)
        menu = input(
            '\n[1] SOMAR\n'
            '[2] MULTIPLICAR\n'
            '[3] MAIOR\n'
            '[4] NOVOS NÚMEROS\n'
            '[5] SAIR DO PROGRAMA\n'
            'Qual a sua opção? → '
        ).strip()
    menu = int(menu)

    if menu == 1:
        print(f'A soma entre {v1} + {v2} = {v1 + v2}')
    elif menu == 2:
        print(f'O produto entre {v1} x {v2} = {v1 * v2}')
    elif menu == 3:
        if v1 > v2:
            print(f'Entre {v1} e {v2} o maior número é {v1}.')
        elif v2 > v1:
            print(f'Entre {v1} e {v2} o maior número é {v2}.')
        else:
            print('Náo existe número maior. Os dois são iguais.')
    elif menu == 4:
        print('Informe os números novamente.')
        v1 = int(input('Primeiro valor: '))
        v2 = int(input('Segundo valor: '))
    elif menu == 5:
        print('Finalizando...')
        sleep(2)
        print('FIM DO PROGRAMA! Volte Sempre!')
