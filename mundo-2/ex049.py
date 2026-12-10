# Refaça o ex009, mostrando a tabuada de um número que o usuário escolher, só que agora utilizando o laço for.

num = int(input('Digite um número pra saber a tabuada: '))                                     
print(f'A tabuada do {num} é:')
for n in range(1, 11):
    print(f'{num} x {n:2} = {num * n}')