#Desenvolva um programa que leia o comprimento de três retas e
#diga ao usuário se elas podem ou não formar um triãgulo.
#a + b > c, a + c > b, b + c >
r1 = float(input('Digite o valor do primeiro lado: '))
r2 = float(input('Digite o valor do segundo lado: '))
r3 = float(input('Digite o valor do terceiro lado: '))

if r1 <= 0 or r2 <= 0 or r3 <= 0:
    print("Os lados devem ser valores positivos.")


if r1 + r2 > r3 and r1 + r3 > r2 and r2 + r3 > r1:
    print('Temos um triagulo!!')
else:
    print('Não temos um triangulo...')
