# Crie um programa que leia nome e duas notas de vários alunos e guarde tudo em uma lista composta.
# No final, mostre um boletim contendo a média de cada um e permita que o usuário possa mostrar as notas
# de cada aluno individualmente.

alunos = []

while True:
    nome = input('Nome: ')
    nota1 = float(input('Nota 1: '))
    nota2 = float(input('Nota 2: '))
    media = (nota1 + nota2) / 2
    alunos.append([nome, [nota1, nota2], media])

    opcao = input('Quer continuar? [S/N]: ').strip().upper()[:1]
    while opcao not in ('S', 'N'):
        print('OPÇÃO INVÁLIDA!')
        opcao = input('Quer continuar? [S/N]: ').strip().upper()[:1]
    if opcao == 'N':
        break

print('-' * 26)
print(f'{"No.":<4} {"NOME":<15} {"MÉDIA":>5}')
print('-' * 26)

for i, aluno in enumerate(alunos, start=1):
    print(f'{i:02d}   {aluno[0]:<15} {aluno[2]:>5.1f}')
print()

while True:
    consulta = int(input(
        'Digite o número do aluno para consultar suas notas. '
        '(Digite 999 para encerrar): '
))
    if consulta == 999:
        break
    elif 1 <= consulta <= len(alunos):
        aluno = alunos[consulta - 1]
        print(f'As notas de {aluno[0]} são: {aluno[1]}')
    else:
        print('NÚMERO DIGITADO NÃO CORRESPONDE A NENHUM ALUNO!')
print('PROGRAMA ENCERRADO!')
