# Escreva um programa que pergunte a quantidade de km percorridos por um carro alugado e a quantidade de dias pelos
# quais ele foi alugado. Calcule o preço a pagar, sabendo que o carro custa R$60.00 por dia e R$0.15 por km rodado.

km = float(input('Quantos km foram percorridos? '))
dias = int(input('Quantos dias de locação? '))
pagar = (0.15 * km) + (60 * dias)

print(f'Como você rodou {km} km em {dias} dias, o valor total a pagar é R${pagar:.2f}.')