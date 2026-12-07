# Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos dólares ela pode comprar.
# Considere o US$1.00 = R$ 3.27

real = float(input('Digite o valor que tem na carteira: R$'))
dolar = 3.27
conversao = real / dolar

print(f'Com os R${real:.2f} que você tem na carteira, dá pra comprar US${conversao:.2f}.')