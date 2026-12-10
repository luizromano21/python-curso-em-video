# Desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu IMC e mostre seu status,
# de acordo com a tabela abaixo:
# Abaixo de 18.5: ABAIXO DO PESO
# Entre 18.5 e 24.9: PESO IDEAL
# Entre 25.0 e 29.9: SOBREPESO
# Entre 30.0 e 39.9: OBESIDADE
# Acima de 40.0: OBESIDADE MÓRBIDA

peso = float(input('Digite o peso (em kg): '))
altura = float(input('Digite a altura (em metros): '))
imc = peso / (altura ** 2)

if imc < 18.5:
    print(f'IMC {imc:.2f}: ABAIXO DO PESO')
elif imc < 25:
    print(f'IMC {imc:.2f}: PESO IDEAL')
elif imc < 30:
    print(f'IMC {imc:.2f}: SOBREPESO')
elif imc < 40:
    print(f'IMC {imc:.2f}: OBESIDADE')
else:
    print(f'IMC {imc:.2f}: OBESIDADE MÓRBIDA')

