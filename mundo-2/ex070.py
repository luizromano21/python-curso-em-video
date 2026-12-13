# Crie um programa que leia o nome e o preço de vários produtos.
# O programa deverá perguntar se o usuário vai continuar. No final mostre:
# A - qual o total gasto na compra.
# B - quantos produtos custam mais de R$1000.00.
# C - qual é o nome do produto mais barato.

total_gasto = 0
cont_prod = 0
mais_1000 = 0
preco_barato = 0
nome_barato = ''

while True:
    nome = input('Digite o produto: ')
    preco = float(input('Digite o preço: '))

    total_gasto += preco
    cont_prod += 1

    if preco > 1000:
        mais_1000 += 1
    if cont_prod == 1 or preco < preco_barato:
        nome_barato = nome
        preco_barato = preco

    opcao = input('Quer continuar cadastrando? [S/N]: ').strip().upper()[:1]
    while opcao not in ('S', 'N'):
        print('OPÇÃO INVÁLIDA!')
        opcao = input('Quer continuar cadastrando? [S/N]: ').strip().upper()[:1]

    if opcao == 'N':
        break

print(f'O total gasto na compra foi R${total_gasto:.2f}.')
print(f'Foram cadastrados {cont_prod} produtos, e {mais_1000} custam mais de R$1000.00')
print(f'O produto mais barato foi {nome_barato} e custou R${preco_barato:.2f}.')
