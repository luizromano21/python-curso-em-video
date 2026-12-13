# Crie um programa que leia a idade e o sexo de várias pessoas .
# A cada pessoa cadastrada, o programa deverá perguntar se a pessoa quer continuar.
# No final mostre:
# A - quantas pessoas tem mais de 18 anos.
# B - quantos homens foram cadastrados.
# C- quantas mulheres tem menos de 20 anos.

maior_18 = 0
homem = 0
mulher = 0
menor_20 = 0

while True:
    idade = int(input('Digite a idade: '))
    sexo = input('Digite o sexo [M/F]: ').strip().upper()[:1]
    while sexo not in ('M', 'F'):
        print('OPÇÃO INVÁLIDA!')
        sexo = input('Digite o sexo [M/F]: ').strip().upper()[:1]

    if idade >= 18:
        maior_18 += 1
    if sexo == 'M':
        homem += 1
    else:
        mulher += 1
        if idade < 20:
            menor_20 += 1

    opcao = input('Quer continuar cadastrando? [S/N]: ').strip().upper()[:1]
    while opcao not in ('S', 'N'):
        print('OPÇÃO INVÁLIDA!')
        opcao = input('Quer continuar cadastrando? [S/N]: ').strip().upper()[:1]
    if opcao == 'N':
        break

print(f'Foram cadastradas {maior_18} pessoas com mais de 18 anos.')
print(f'Foram cadastrados {homem} homens.')
print(f'Foram cadastradas {mulher} mulheres, e {menor_20} delas tem menos de 20 anos.')
