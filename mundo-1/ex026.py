# Faça um programa que leia uma frase pelo teclado e mostre:
# -> Quantas vezes aparece a letra "A".
# -> Em que posição ela aparece a primeira vez.
# -> em que posição ela aparece a última vez.

frase = str(input('Digite uma frase: ')).strip().upper()

print(f'A letra A aparece {frase.count('A')}') # .count conta quantas vezes a letra A aparece na frase
print(f'A letra A aparece a primeira vez na posição {frase.find('A') + 1}.') # .find varre a string da esq. para dir.
print(f'A letra A aparece a última vez na posição {frase.rfind('A') + 1}.') # .rfind varre a string da dir. para esq.