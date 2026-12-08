# Escreva um programa que faça o computador "pensar" em um número inteiro entre 0 e 5, e peça para o usuário tentar
# descobrir qual foi o número escolhido pelo computador. 
# O programa deverá escrever na tela se o usuário venceu ou perdeu.

from random import randint 

computador = randint(0, 5)
usuario = int(input('Tente adivinhar o número que o computador escolheu: '))

if computador == usuario:
    print(f'O computador escolheu {computador} e você escolheu {usuario}.')
    print('VOCÊ VENCEU!')
else:
    print(f'O computador escolheu {computador} e você escolheu {usuario}.')
    print('O COMPUTADOR VENCEU!')
    