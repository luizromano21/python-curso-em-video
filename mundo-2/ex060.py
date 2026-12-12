# Faça um programa que leia um número qualquer e mostre o seu fatorial.
# Ex: 5! = 5x4x3x2x1 = 120

n = int(input('Digite um número para calcular seu Fatorial: '))
f = 1

print(f'Calculando {n}! = ', end='')

while n > 0:
    print(n, end='')
    print(' x ' if n > 1 else ' = ', end='')
    f *= n
    n -= 1

print(f)