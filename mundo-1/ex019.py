# Faça um programa de um professor que quer sortear um dos seus quatro alunos para apagar o quadro. 
# O programa deve ler o nome deles e escrever o nome do escolhido.

from random import choice

n1 = str(input('Digite o nome do 1º aluno: '))
n2 = str(input('Digite o nome do 2º aluno: '))
n3 = str(input('Digite o nome do 3º aluno: '))
n4 = str(input('Digite o nome do 4º aluno: '))
lista = [n1, n2, n3, n4]

print(f'O nome do escolhido para apagar o quadro é {choice(lista)}.')