# Crie um programa que leia o nome de uma cidade e diga se ela começa ou não com o nome 'Santo'

cidade = str(input('Digite o nome da cidade: ')).strip().capitalize()
lista = cidade.split(' ')

print(lista[0] == 'Santo')