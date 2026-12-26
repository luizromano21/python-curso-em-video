# Faça um programa que leia o nome e peso de várias pessoas guardando tudo em uma lista.
# No final mostre:
# A - Quantas pessoas foram cadastradas.
# B - Uma listagem com as pessoas mais pesadas.
# C - Uma listagem com as pessoas mais leves.

pessoas = []
dados = []
cadastradas = 0
mais_leves = []
mais_pesadas = []

while True:
    dados.append(input('Nome: '))
    dados.append(float(input('Peso: ')))
    pessoas.append(dados[:])
    dados.clear()
    cadastradas += 1

    opcao = input('Quer continuar? [S/N]: ').strip().upper()[:1]
    while opcao not in ('S', 'N'):
        print('OPÇÃO INVÁLIDA!')
        opcao = input('Quer continuar? [S/N]: ').strip().upper()[:1]
    if opcao == 'N':
        break

maior_peso = pessoas[0][1]
menor_peso = pessoas[0][1]

for pessoa in pessoas:
    if pessoa[1] > maior_peso:
        maior_peso = pessoa[1]
    if pessoa[1] < menor_peso:
        menor_peso = pessoa[1]

for pessoa in pessoas:
    if pessoa[1] == maior_peso:
        mais_pesadas.append(pessoa[0])
    if pessoa[1]  == menor_peso:
        mais_leves.append(pessoa[0])

print(f'Ao todo, foram cadastradas {cadastradas} pessoas.')
print(f'O maior peso foi de {maior_peso}. Pessoas: {mais_pesadas}.')
print(f'O menor peso foi de {menor_peso}. Pessoas: {mais_leves}.')
