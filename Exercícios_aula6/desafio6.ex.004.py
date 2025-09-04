#Leia quanto dinheiro uma pessoa tem na carteira e mostre quantos dolares ela pode comprar.

real = float(input('Quanto dinheiro você tem na carteira? R$'))

dolar = real / 5.45
euro = real / 6.35

print('Com R${:.2f}: \n-Dolares: US${:.2f} \n-Euro: £${:.2f} '.format(real, dolar, euro))
