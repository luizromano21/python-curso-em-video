# Crie um programa onde o usuário possa digitar vários valores numéricos e cadastre-os
# em uma lista. Caso o número já exista lá dentro, ele não será adicionado.
# No final, serão exibidos todos os valores únicos digitados, em ordem crescente.

valores = []

while True:
    numero = int(input('Digite um valor: '))

    if numero not in valores:
        valores.append(numero)
        print('Valor adicionado com sucesso!')
    else:
        print('Valor duplicado! Não vou adicionar...')

    opcao = input('Quer continuar? [S/N]: ').strip().upper()[:1]
    while opcao not in ('S', 'N'):
        print('OPÇÃO INVÁLIDA!')
        opcao = input('Quer continuar? [S/N]: ').strip().upper()[:1]
    if opcao == 'N':
        break

valores.sort()
print(f'Os valores digitados foram {valores}.')
