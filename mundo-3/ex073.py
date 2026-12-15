# Crie uma tupla preenchida com os 20 primeiros colocados da tabela do campeonato 
# brasileiro de futebol.
# Depois mostre:
# A - Apenas os 5 primeiros colocados.
# B - Os útimos 4 colocados.
# C - Uma lista com os times em ordem alfabética
# D - Em que posição está o time da Chapecoense.

tabela = ('Flamengo', 'Palmeiras', 'Cruzeiro', 'Fluminense', 'Atlético-PR', 'Bahia', 
          'Atlético-MG', 'Bragantino', 'Santos', 'São Paulo', 'Vasco', 'Coritiba',
          'Vitória', 'Botafogo', 'Corinthians', 'Grêmio', 'Mirassol',
          'Internacional', 'Remo', 'Chapecoense')

print(f'Os cinco primeiros colocados do Brasileirão são {tabela[0:5]}')
print(f'Os quatro últimos colocados são {tabela[-4:]}')
print(f'Times em ordem alfabética: {sorted(tabela)}')
print(f'A Chapecoense está na {tabela.index('Chapecoense') + 1}ª posição.')