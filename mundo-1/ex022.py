# Crie um programa que leia o nome completo de uma pessoa e mostre:
# O nome com todas as letras maiúsculas
# O nome com todas as letras minúsculas
# Quantas letras tem (sem considerar espaços).
# Quantas letras tem o primeiro nome.

nome = str(input('Digite o nome completo: ')).strip() # .strip elimina os espaços (antes/depois)
print('Analisando seu nome...')

#nome com todas as letras maiúsculas
print('Seu nome em maiúsculas é {}'.format(nome.upper()))

#nome com todas as letras minúsculas
print('Seu nome em minúsculas é {}'.format(nome.lower()))

#quantas letras tem (sem espaços)
print('Seu nome tem ao todo {} letras'.format(len(nome) - nome.count(' ')))

#quantas letras tem no primeiro nome
# print('Seu primeiro nome tem {} letras'.format(nome.find(' ')))
nome = nome.split()
print('Seu primeiro nome é {}, e ele tem {} letras'.format(nome[0], len(nome[0])))
