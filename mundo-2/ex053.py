# Crie um programa que leia uma frase qualquer e diga se ela é um palíndromo, desconsiderando os espaços.
# Exemplos de palíndromos: APÓS A SOPA, A SACADA DA CASA, A TORRE DA DERROTA, O LOBO AMA O BOLO
# ANOTARAM A DATA DA MARATONA.

frase = str(input('Digite uma frase: ')).strip().upper()
palavras = frase.split() #fatia uma string em várias partes e devolve essas partes dentro de uma lista
junto = ''.join(palavras) #pega a lista de strings e cola tudo em um único texto

inverso = ''
for letra in range(len(junto) - 1, -1, -1):
    inverso += junto[letra]

# linhas 9, 10 e 11, podem ser substituídas por:
# inverso = junto[::-1]

if inverso == junto:
    print('Temos um palíndromo!')
else:
    print('Não é um palíndromo!')