# Crie um programa que faça o computador jogar Jokenpô com você.

import random

print('VAMOS JOGAR JOKENPÔ?')

comandos = ['PEDRA', 'PAPEL', 'TESOURA']

usuario = input('Escolha PEDRA, PAPEL OU TESOURA: ').strip().upper()
computador = random.choice(comandos)

print(f'Computador escolheu: {computador}')

if usuario == 'PEDRA' and computador == 'TESOURA' or \
usuario == 'TESOURA' and computador == 'PAPEL' or \
usuario == 'PAPEL' and computador == 'PEDRA':
    print('VOCÊ VENCEU!')
elif usuario == computador:
    print('EMPATE!')
else:
    print('COMPUTADOR VENCEU!')