# Faça um progrma que ajude um jogador da MEGA SENA a criar palpites. O programa vai 
# perguntar quantos jogos serão gerados e vai sortear 6 números entre 1 e 60 para cada 
# jogo, cadastrando tudo em uma lista composta.


from random import randint

total_jogos = []
aux_jogo = []
q_jogos = int(input('Quantos jogos serão gerados? '))

for _ in range(0, q_jogos):
    while True:
        numero = randint(1, 60)
        if numero not in aux_jogo:
            aux_jogo.append(numero)
        if len(aux_jogo) == 6:
            break

    aux_jogo.sort()
    total_jogos.append(aux_jogo[:])
    aux_jogo.clear()

print(f'Foram gerados {q_jogos} jogos!')
for i, jogo in enumerate(total_jogos, start=1):
    print(f'Jogo {i:02d}: [ ', end='')
    for numero in jogo:
        print(f'{numero:02d}', end=' ')
    print(']')
