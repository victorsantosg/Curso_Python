#leia o comprimento do cateto oposto e do cateto adjacente de um triangulo retângulo, calcule e mostre
#o comprimento da hipotenusa.

import math

c_op = float(input('Digite o cateto oposto: '))
c_adj = float(input('Digite o cateto adjacente: '))

#>>> Diferentes formas:
#hip = (c_op**2 + c_adj**2) ** (1/2)
#hip = math.sqrt(math.pow(c_op, 2) + math.pow(c_adj, 2))
hip = math.hypot(c_op, c_adj)

print('O comprimento da hipotenusa é: {:.2f}'.format(hip))