# Crie um programa que leia vários números inteiros pelo teclado.
# O programa só vai parar quando o usuário digitar o valor 999, que é a condição de parada.
# No final mostre quantos números foram digitados e qual foi a soma entre eles.

num_digitados = 0
soma_num = 0
num = int(input('Digite um número: '))

while num != 999:
    num_digitados += 1
    soma_num += num
    num = int(input('Digite um número: '))

print('PROGRAMA FINALIZADO!')
print(f'Foram digitados {num_digitados} números e a soma entre eles é {soma_num}.')