# Faça um programa que leia cinco valores numéricos e guarde-os em uma lista.
# No final mostre qual foi a maior e o menor valor digitado e as suas respectivas
# posições na lista.

valores = []
for cont in range(0, 5):
    valores.append(int(input('Digite um valor: ')))

maior = max(valores)
menor = min(valores)

pos_maior = []
for i, v in enumerate(valores, start=1):
    if v == maior:
        pos_maior.append(i)
pos_menor = []
for i, v in enumerate(valores, start=1):
    if v == menor:
        pos_menor.append(i)

print(f'Os valores digitados foram {valores}.')
print(f'O maior número digitado foi {maior}, nas posições {pos_maior}.')
print(f'O menor número digitado foi {menor}, nas posições {pos_menor}.')
