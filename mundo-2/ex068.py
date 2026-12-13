# Faça um programa que jogue par ou ímpar com o computador. O jogo só será interrompido 
# quando o jogador perder,
# mostrando o total de vitórias consecutivas que ele conquistou no final do jogo.

from random import randint


cont = 0
while True:
    usuario = int(input('Digite um número: '))
    escolha = input('Par ou Ímpar [P/I]: ').strip().upper()
    while escolha not in ('P', 'I'):
        escolha = input('Opção inválida! Par ou Ímpar [P/I]: ').strip().upper()

    computador = randint(0, 10)
    soma = usuario + computador
    print(f'Você escolheu {usuario} e o computador escolheu {computador}. Deu {soma}.')

    if escolha == 'P':
        if soma % 2 == 0:
            print('PAR! VOCÊ GANHOU!')
            cont += 1
        else:
            print('ÍMPAR! O COMPUTADOR GANHOU!')
            break
    elif escolha == 'I':
        if soma % 2 != 0:
            print('ÍMPAR! VOCÊ GANHOU!')
            cont += 1
        else:
            print('PAR! O COMPUTADOR GANHOU!')
            break

print(f'Você ganhou {cont} vezes consecutivas.')
