# Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triâgulo retângulo 
# Calcule e mostre o comprimento da hipotenusa.

from math import hypot

co = float(input('Comprimento do cateto oposto: '))
ca = float(input('Comprimento do cateto adjacente: '))
hi = hypot(co, ca)

print(f'A hipotenusa vai medir {hi:.2f}')

# caso não queira importar o módulo o código abaixo substitui.
"""
co = float(input('Comprimento do cateto oposto: '))
ca = float(input('Comprimento do cateto adjcente: '))
hi = (co ** 2 + ca ** 2) ** (1/2)
print('A hipotenusa vai medir {:.2f}'.format(hi))
"""