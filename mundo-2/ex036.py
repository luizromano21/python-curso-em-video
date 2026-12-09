# Escreva um programa para aprovar o empréstimo bancário para a compra de uma casa.
# O programa vai perguntar o valor da casa, o salário do comprador e em quantos anos ele vai pagar.
# Calcule o valor da prestação mensal, sabendo que ele não pode exceder 30% do salário ou o empréstimo será negado.

imovel = float(input('Digite o valor do imóvel: R$'))
salario = float(input('Digite o valor do salário: R$'))
anos = int(input('Em quantos anos vai pagar? '))

prestacao = imovel / (anos * 12)
porcentagem = salario * 30 / 100

print(f'Para pagar uma casa de R${imovel:.2f} em {anos} anos, a prestação será de R${prestacao:.2f}.')

if prestacao <= porcentagem:
    print('EMPRÉSTIMO APROVADO!')
else:
    print('EMPRÉSTIMO NEGADO! A prestação consome mais de 30% do salário.')
