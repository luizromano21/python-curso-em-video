# Crie um programa que leia o ano de nascimento de sete pessoas.
# No final, mostre quantas pessoas ainda não atingiram a maioridade e quantas já são maiores

from datetime import date

atual = date.today().year
maior = 0
menor = 0

for a in range(1 , 8):
    nascimento = int(input(f'Digite o ano de nascimento da {a}ª pessoa: '))
    idade = atual - nascimento

    if idade >= 18:
        maior += 1
    else:
        menor += 1

print(f'Das pessoas digitadas, {menor} ainda não atingiram a maioridade, e {maior} já são maiores.')