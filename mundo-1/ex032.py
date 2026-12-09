# Faça um programa que leia um número qualquer e mostre se ele é bissexto.

ano = int(input('Digite o ano: '))
if ano % 4 == 0:
    if ano % 100 == 0:
        if ano % 400 == 0:
            print(f'O ano {ano} É BISSEXTO!')
        else:
            print(f'O ano {ano} NÃO É BISSEXTO!')
    else:
        print(f'O ano {ano} É BISSEXTO!')
else:
    print(f'O ano {ano} NÃO É BISSEXTO!')
