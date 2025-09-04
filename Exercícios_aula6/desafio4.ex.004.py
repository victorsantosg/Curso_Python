n1 = int(input('Digite um número: '))
n2 = int(input('Digite outro número: '))
s = n1+n2
m = n1*n2
d = n1/n2
di = n1//n2
e = n1**n2             #\n serve para quebrar a linha em um print  #end='' serve para juntar um print ao outro
print('A soma vale: {},\n o produto vale: {}\n e a divisão vale: {:.3f}'.format(s, m, d), end=' >> '),
print('Divisão inteira {} e potencia {}'.format(di, e))