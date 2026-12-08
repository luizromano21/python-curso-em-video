# Escreva um programa que leia a velocidade de um carro. Se ele ultrapassar 80km/h mostre uma mensagem dizendo que foi multado. A multa vai custar R$7,00 por cada km acima do limite.

velocidade = float(input('Digite a velocidade: '))

if velocidade > 80:
    multa = velocidade - 80
    vmulta = multa * 7.00
    print('MULTADO!')
    print(f'Você passou a {velocidade} km/h, {multa} km acima do limite permitido.')
    print(f'O valor da multa é R${vmulta:.2f}')
else:
    print('Velocidade permitida!')
print('BOA VIAGEM! DIRIJA EM SEGURANÇA!')