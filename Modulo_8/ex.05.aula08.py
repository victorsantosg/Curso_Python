#Leia o nome de quatro alunos e mostre a ordem sorteada.
from random import shuffle

a_1 = input('Aluno 1: ')
a_2 = input('Aluno 2: ')
a_3 = input('Aluno 3: ')
a_4 = input('Aluno 4: ')

lista = [a_1, a_2, a_3, a_4]

shuffle(lista)

print('Ordem de apresentação: ')
print(lista)