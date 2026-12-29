# Crie um programa que gerencie o aproveitamento de um jogador de futebol. O programa 
# vai ler o nome do jogador e quantas partidas ele jogou. Depois vai ler a quantidade de
# gols feitos em cada partida. No final, tudo isso será guardado em um dicionário,
# incluindo o total de gols feitos durante o campeonato.

jogador = {}
gols = []

jogador['nome'] = input('Nome do jogador: ')
partidas = int(input(f'Quantas partidas {jogador["nome"]} jogou? '))
for g in range(0, partidas):
    gols.append(int(input(f'Quantos gols na partida {g + 1}? ')))
    
jogador['gols'] = gols
jogador['total'] = sum(gols)

print('-' * 60)
print(jogador)
print('-' * 60)

for chave, valor in jogador.items():
    print(f'{chave} = {valor}')
print('-' * 60)

print(f'O jogador {jogador["nome"]} jogou {partidas} partidas.')
for ind, val in enumerate(gols):
    print(f'-> Na partida {ind + 1}, fez {val} gols.')
print(f'Foi um total de {jogador["total"]} gols.')
print('-' * 60)
