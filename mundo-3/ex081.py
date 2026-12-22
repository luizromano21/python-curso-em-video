# Crie um programa que vai ler vários números e colocar em uma lista.
# Depois disso mostre:
# A - Quantos números foram digitados.
# B - A lista de valores ordenada de forma decrescente.
# C - Se o valor 5 foi ou não digitado e está ou não na lista.


lista = []

while True:
    lista.append(int(input('Digite um valor: ')))
    
    opcao = input('Quer continuar? [S/N]: ').strip().upper()[:1]
    while opcao not in ('S', 'N'):
        print('OPÇÃO INVÁLIDA!')
        opcao = input('Quer continuar? [S/N]: ').strip().upper()[:1]
    if opcao == 'N':
        break

print(f'Foram digitados {len(lista)} números.')  # A

lista.sort(reverse=True)
print(f'Os números digitados em ordem decrescente foram {lista}.')  # B

if 5 in lista:
    print('O valor 5 FOI digitado!')  
else:
    print('O valor 5 NÃO FOI digitado!')  # C
