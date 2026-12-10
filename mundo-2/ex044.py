# Elabore um programa que calcule o valor a ser pago por um produto,
# considerando o seu preço normal e condição de pagamento:
# - À vista - Dinheiro - 10% de desconto
# - À vista - Cartão - 5% de desconto
# - Em até 2x - Cartã0 - Preço normal
# - Em 3x ou mais - Cartão - 20% juros

preco = float(input('Digite o preço do produto: R$'))
menu = '''Qual será a forma de pagamento ?
[ 1 ] À VISTA - DINHEIRO 
[ 2 ] À VISTA - CARTÃO 
[ 3 ] PARCELADO - CARTÃO
→ '''

pagamento = input(menu).strip()

while pagamento not in ('1', '2', '3'):
    print('OPÇÃO INVÁLIDA!')
    pagamento = input(menu).strip()

pagamento = int(pagamento)

dinheiro = preco - (preco * 10 / 100)
cartao_vista = preco - (preco * 5 / 100)
cartao_3x = preco + (preco * 20 / 100)

if pagamento == 1:
    print(f'Para pagamento à vista, no dinheiro - 10% de desconto.\n'
          f'Valor com desconto → R${dinheiro:.2f}')
elif pagamento == 2:
    print(f'Para pagamento à vista, no cartão - 5% de desconto. \n'
          f'Valor com desconto → R${cartao_vista:.2f}')
elif pagamento == 3:
    parcela = int(input('Quer parcelar em quantas vezes? → '))

    while parcela < 2:
        print('OPÇÃO INVÁLIDA! Para parcelar, informe 2 ou mais vezes.')
        parcela = int(input('Quer parcelar em quantas vezes? → '))

    if parcela <= 2:
        print(f'Para pagamento parcelado em 2x, no cartão - sem acréscimo.\n'
              f'Valor → R${preco:.2f}\nEm 2x de R${preco / 2:.2f}')
    else:
        print(f'Para pagamento parcelado em 3x ou mais, no cartão - acréscimo de 20%.\n'
              f'Valor com acrécimo → R${cartao_3x:.2f}\nEm {parcela}x de R${cartao_3x / parcela:.2f}')