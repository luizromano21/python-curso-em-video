# Crie um programa que leia vários números inteiros pelo teclado.
# O programa só vai parar quando o usuário digitar 999. Que é a condição de parada.
# No final mostre quantos números foram digitados e mostre a soma entre eles (sem flag).

cont_numero = 0
soma_numero = 0

while True:
    numero = int(input('Digite um número: ')) 
    if numero == 999:
        break
    cont_numero += 1
    soma_numero += numero

print(f'Foram digitados {cont_numero} números, e a soma entre eles é {soma_numero}.')
