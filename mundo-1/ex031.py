# Desenvolva um programa que pergunte a distância de uma viagem em km.
# Calcule o preço da passagem, cobrando R$0.50 por km para viagens até 200 km e R$0.45 para viagens mais longas.

dist = float(input('Digite a distância: '))
if dist <= 200:
    print(f'O preço da passagem é R$0.50 por km, o valor total é R${dist * 0.50:.2f}.')
else:
    print(f'O preço da passagem é R$0.45 por km, o valor total é R${dist * 0.45:.2f}')
