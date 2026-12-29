# Faça um programa que leia nome e média (min 7.0) de um aluno, guardando também 
# a situação (Aprovado/Reprovado) em um dicionário.
# No final, mostre o conteúdo da estrutura na tela.

aluno = {}

aluno['nome'] = input('Nome: ')
nota1 = float(input('Nota 1: '))
nota2 = float(input('Nota 2: '))
aluno['média'] = (nota1 + nota2) / 2

if aluno['média'] >= 7.0:
    aluno['situação'] = 'Aprovado'
else:
    aluno['situação'] = 'Reprovado'

print('-' * 20)
for k, v in aluno.items():
    print(f'{k} = {v}.')
print('-' * 20)
