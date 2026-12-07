# Crie um programa que leia o nome completo de uma pessoa e mostre:
# O nome com todas as letras maiúsculas
# O nome com todas as letras minúsculas
# Quantas letras tem (sem considerar espaços).
# Quantas letras tem o primeiro nome.

nome = str(input('Digite o nome completo: ')).strip() # .strip elimina os espaços (antes/depois)
print('Analisando seu nome...')

#nome com todas as letras maiúsculas
print(f'Seu nome em maiúsculas é {nome.upper()}')

#nome com todas as letras minúsculas
print(f'Seu nome em minúsculas é {nome.lower()}')

#quantas letras tem (sem espaços)
print(f'Seu nome tem ao todo {len(nome) - nome.count(' ')} letras')

#quantas letras tem no primeiro nome
# print(f'Seu primeiro nome tem {nome.find(' ')} letras')
nome = nome.split()
print(f'Seu primeiro nome é {nome[0]}, e ele tem {len(nome[0])} letras')
