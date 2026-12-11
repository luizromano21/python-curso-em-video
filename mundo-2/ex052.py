# Faça um programa que leia um número inteiro e diga se ele é ou não um número primo.
num = int(input('Digite um número pra saber se ele é primo: '))
divisores = 0

for c in range(1, num + 1):
    if num % c == 0:
        print('\033[32m', end='' ) # pra adicionar a cor verde aos números divíveis.
        divisores += 1
    else:
        print('\033[31m', end='') # pra adicionar a cor vermelha aos números não divisíveis.
    print(c, end=' ')

print(f'\n\nO número {num} foi divisível {divisores} vezes.')

if divisores == 2:
    print('Por isso, ele É PRIMO!')
else:
    print('Por isso, ele NÃO É PRIMO!')