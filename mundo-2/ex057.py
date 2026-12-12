# Faça um programa que leia o sexo de uma pessoa, mas só aceite os valores 'M' ou 'F'.
# Caso esteja errado, peça a digitação novamente até ter um valor correto.

sexo = input('Informe o sexo [M/F]: ').strip().upper()[:1]

while sexo not in ('M', 'F'):
    print('DADOS INVÁLIDOS!')
    sexo = input('Informe o sexo [M/F]: ').strip().upper()[:1]

print(f'Sexo {sexo} registrado com sucesso!')