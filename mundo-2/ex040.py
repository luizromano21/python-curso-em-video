# Crie um programa que leia as notas de um aluno e calcule sua média. Mostrando uma mensagem no final.
# de acordo com a média atingida:
# Média abaixo de 6.0 : PROVA DE RECUPERAÇÃO
# Média maior ou igual a 6.0: APROVADO

# Exercício modificado para atenter a média de notas e aprovação do SENAC EAD.
# Notas: PTI (20%) | Quiz (20%) | Prova (60%) 
# Média menor que 6.0 faz a PROVA DE RECUPERAÇÃO.
# O programa deve mostrar a nota mínima que deve ser tirada na prova para atingir 
# a média 6.0.
# OBS: Só pode realizar a prova de recuperação quem fez a prova presencial.
# Maior nota entre a média final e a nota da prova de recuperaçÃo passa a ser 
# a média final.


pti = float(input('Digite a nota da PTI: '))
quiz = float(input('Digite a nota do Quiz: '))
nota_min = (6.0 - ((pti * 0.20) + (quiz * 0.20))) / 0.60 
opcao = str(input('Vai fazer a prova presencial? [S/N] ')).strip().upper() 

while opcao not in ('S', 'N'):
    print('OPÇÃO INVÁLIDA!')
    opcao = input('Vai fazer a prova presencial? [S/N] ').strip().upper()

if opcao == 'S':
    print(f'A nota mínima da prova deve ser {nota_min:.2f}, para atingir a média 6.0.')
    prova = float(input('Digite a nota da prova: '))
    media = (pti * 20 / 100) + (quiz * 20 / 100) + (prova * 60 / 100)
    if media < 6.0:
        print('Fazer PROVA DE RECUPERAÇÃO!')
        print('OPÇÃO INVÁLIDA!')
        opcao2 = str(input('Fez a prova de recuperação? [S/N] ')).strip().upper()
    
        while opcao2 not in ('S', 'N'):
            opcao2 = input('Fez a prova de recuperação? [S/N] ').strip().upper()
        
        if opcao2 == 'S':
            provar = float(input('Digite a nota da prova: '))
            media = max(media, provar)
            if media < 6.0:
                print('REPROVADO!')    
            else:
                print(f'APROVADO! Sua média final foi {media:.2f}')
        elif opcao2 == 'N':
            print('REPROVADO!')
    else:
        print(f'APROVADO! Sua média final foi {media:.2f}')
if opcao == 'N':
    print('REPROVADO!')
