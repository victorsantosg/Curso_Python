#Escreva um programa que leia a velocidade de um carro.
#Se ele ultrapassar 80Km/h, mostre uma mensagem dizendo que ele foi multado.
#A multa vai custar R$7,00 por cada km acima do limite.

limite_vel = 80
valor_multa = 7

vel_veículo = float(input('Qual velocidade estava seu veículo? '))

if vel_veículo > 80:
    diferença_vel = vel_veículo - limite_vel
    valor_final = valor_multa * diferença_vel
    print('Você foi multado! Você estava há {} km/h em uma via com limite de {} km/h. Valor a pagar: R${}'.format(vel_veículo, limite_vel, valor_final))
else:
    print('Você não foi multado! Boa viagem!!')