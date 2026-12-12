# Crie um programa que leia vários números inteiros pelo teclado.
# No final da execução, mostre a média entre todos os valores 
# e qual foi o maior e o menor valores lidos.
# O programa deve perguntar ao usuário se quer ou não continuar a digitar valores.

soma_valores = 0
cont_valores = 0
maior = 0
menor = 0
continuar = 'S'

while continuar == 'S':
    num = int(input('Digite um número: '))
    soma_valores += num
    cont_valores += 1
    
    if cont_valores == 1:
        maior = num
        menor = num
    else:
        if num > maior:
            maior = num
        elif num < menor:
            menor = num

    continuar = input('Quer continuar? [S/N]: ').strip().upper()
    while continuar not in ('S', 'N'):
        print('ENTRADA INVÁLIDA!')
        continuar = input('Quer continuar? [S/N]: ').strip().upper()

print('PROGRAMA FINALIZADO!')
print(f'A média dos números digitados é {soma_valores / cont_valores:.2f}.')
print(f'O maior número digitado foi {maior} e o menor número digitado foi {menor}.')
