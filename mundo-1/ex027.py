# Faça um programa que leia o nome completo de uma pessoa.
# Mostrando em seguida, o primeiro e o último nome
# Ex. Ana Maria de Souza
# Primeiro: Ana
# Último: Souza

nome = str(input('Digite o nome completo: ')).strip().upper()
lista = nome.split(' ')
print(f'Primeiro nome: {lista[0]}')
print(f'Último nome: {lista[-1]}')
