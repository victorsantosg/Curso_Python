#Refaça o desafio 035 dos triângulos , acrescentando o recurso de mostrar que tipo de triângulo será formado:
#Equilátero: todos os lados iguais. Isósceles: dois lados iguais. Escaleno: todos os lados diferentes.
from numpy.testing.print_coercion_tables import print_new_cast_table

r1 = float(input('Digite o valor do primeiro lado: '))
r2 = float(input('Digite o valor do segundo lado: '))
r3 = float(input('Digite o valor do terceiro lado: '))

if r1 <= 0 or r2 <= 0 or r3 <= 0:
    print("Os lados devem ser valores positivos.")

if r1 + r2 > r3 and r1 + r3 > r2 and r2 + r3 > r1:
    if r1 == r2 == r3:
        print('Triangulo Equilátero!')
    elif r1 != r2 != r3 != r1:
        print('Triangulo Escaleno!')
    else:
        print('Triangulo Isósceles!')

else:
    print('Não temos um triangulo...')
