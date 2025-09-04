#Leia um número inteiro qualquer e mostre a sua tabuada.

num = int(input('Digite um numero: '))

cont = 0
print('-'*12)

while cont <= 10:
    tab = num * cont
    print('{:2} x {:2} = {:2}'.format(num, cont, tab))
    cont += 1

print('-'*12)

