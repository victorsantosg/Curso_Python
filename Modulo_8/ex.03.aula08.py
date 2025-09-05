#Leia um angulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo.

import math

ang = float(input('Digite um angulo que você deseja: '))

seno = math.sin(math.radians(ang))
coseno = math.cos(math.radians(ang))
tangente = math.tan(math.radians(ang))
print('-'*35)
print('O angulo de: {} Tem o SENO de: {:.2f}'.format(ang, seno))
print('O angulo de: {} Tem o COSSENO: {:.2f}'.format(ang, coseno))
print('O angulo de: {} Tem a TANGENTE de: {:.2f}'.format(ang, tangente))
print('-'*35)

#Para calcular o seno, cosseno e tangente de um ângulo (α) num
# triângulo retângulo, use estas fórmulas:
# sen(α) = cateto oposto / hipotenusa,
# cos(α) = cateto adjacente / hipotenusa
# tan(α) = cateto oposto / cateto adjacente.