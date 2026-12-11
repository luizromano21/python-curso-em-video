# Desenvolva um programa que leia o nome, idade e sexo de 4 pessoas.
# No final do programa, mostre: 1- a média de idade do grupo, 2 - qual é o nome do homem mais velho
# e 3 - quantas mulheres tem menos de 20 anos.

soma_idade = 0
m_menos_20 = 0
total_mulheres = 0
idade_h_mais_velho = 0
nome_h_mais_velho = ''

for n in range(1, 5):
    nome = input(f'Digite o nome da {n}ª pessoa: ').strip().title()
    idade = int(input(f'Digite a idade da {n}ª pessoa: '))
    sexo = input(f'Digite o sexo da {n}ª pessoa [M/F]: ').strip().upper()
    soma_idade += idade

    if sexo == 'M':
        if idade > idade_h_mais_velho:
            idade_h_mais_velho = idade
            nome_h_mais_velho = nome
    elif sexo == 'F':
        total_mulheres += 1
        if idade < 20:
            m_menos_20 += 1

media_idade = soma_idade / 4

print(f'\nA média de idade do grupo é de {media_idade:.1f} anos.')  # 1

if idade_h_mais_velho > 0:
    print(f'O homem mais velho tem {idade_h_mais_velho} anos e se chama {nome_h_mais_velho}.')  # 2
else:
    print('Nenhum homem foi cadastrado no grupo.')

if total_mulheres == 0:
    print('Nenhuma mulher foi cadastrada no grupo.')
elif m_menos_20 == 0:
    print('Nenhuma mulher cadastrada tem menos de 20 anos.')
else:
    print(f'Ao todo são {m_menos_20} mulheres com menos de 20 anos.')  # 3
