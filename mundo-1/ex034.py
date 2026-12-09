# Escreva um programa que pergunte o salário de um funcionário e calcule o valor do seu aumento.
#  Para salários até R$1250.00, o aumento é de 15%. Pa salários superiores o aumento é de 10%.

salario = float(input('Digite o salário: R$'))

if salario <= 1250:
    print(f'Seu aumento é de 15%. O novo valor é R${salario + (salario * 15 / 100):.2f}.')
else:
    print(f'Seu aumento é de 10%. O novo valor é R${salario + (salario * 10 / 100):.2f}.')