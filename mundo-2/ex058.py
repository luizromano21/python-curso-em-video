# Melhore o jogo do desafio 028 onde o computador vai "pensar" em um número de 0 a 10.
# Só que agora o jogador vai tentar adivinhar até acertar, mostrando no final quantos palpites foram necessários.
# Em cada tentativa errada, de uma dica se o número escolhido é maior ou menor.

from random import randint

computador = randint(0, 10)

print('Sou seu computador e acabei de pensar em um número entre 0 e 10.')
print('Tente adivinhar o número!')

acertou = False
palpites = 0

while not acertou:
    usuario = input('Qual é o seu palpite? ').strip()
    
    while usuario not in (
        '0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10'
    ):
        print('NÚMERO INVÁLIDO!')
        usuario = input('Qual é o seu palpite? ').strip()
    
    usuario = int(usuario)
    palpites += 1

    if usuario == computador:
        acertou = True
    elif usuario < computador:
        print('MAIOR... Tente novamente!')
    else:
        print('MENOR... Tente novamente!')

print(f'ACERTOU! Foram necessários {palpites} palpites.')
