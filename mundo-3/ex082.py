# Crie um programa que vai ler vários números e colocar em uma lista.
# Depois disso, crie duas listas extras que vão conter apenas os valores pares e os 
# valores ímpares digitados, respectivamente.
# Ao final, mostre o conteúdo das três listas geradas.

lista = []
lista_par = []
lista_impar = []

while True:
    numero = int(input('Digite um número: '))
    lista.append(numero)
    if numero % 2 == 0:
        lista_par.append(numero)
    else:
        lista_impar.append(numero)

    opcao = input('Quer continuar? [S/N]: ').strip().upper()[:1]
    while opcao not in ('S', 'N'):
        print('OPÇÃO INVÁLIDA!')
        opcao = input('Quer continuar? [S/N]: ').strip().upper()[:1]
    if opcao == 'N':
        break

print(f'Os números digitados foram {lista}.')
print(f'Os números pares digitados foram {lista_par}.')
print(f'Os números ímpares digitados foram {lista_impar}.')
