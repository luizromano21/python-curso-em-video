# Aprimore o desafio anterior, mostrando no final:
# A - A soma de todos os valores pares digitados.
# B - A soma dos valores da terceira coluna.
# C - O maior valor da segunda linha.

matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
soma_par = 0
soma_coluna_3 = 0

for lin in range(0, 3):
    for col in range(0, 3):
        matriz[lin][col] = int(input(f'Digite um valor para [{lin}, {col}]: '))
        if matriz[lin][col] % 2 == 0:
            soma_par += matriz[lin][col]

for lin in range(0, 3):
    soma_coluna_3 += matriz[lin][2]

maior_linha_2 = matriz[1][0]
for col in range(0, 3):
    if matriz[1][col] > maior_linha_2:
        maior_linha_2 = matriz[1][col]

for lin in range(0, 3):
    for col in range(0, 3):
        print(f'[{matriz[lin][col]:^5}]', end=' ')
    print()

print(f'A soma de todos os valores pares digitados é {soma_par}.')
print(f'A soma dos valores da terceira coluna é {soma_coluna_3}.')
print(f'O maior valor da segunda linha é {maior_linha_2}.')
