# Faça um programa que calcule a soma entre todos os números que são múltiplos de 3 
# e que se encontram no intervalo entre 1 e 500.

soma = 0
for c in range(1, 501):
    if c % 3 == 0:
        print(c)
        soma += c
print(f'\n\nA soma entre os números múltiplos de 3 é {soma}')
