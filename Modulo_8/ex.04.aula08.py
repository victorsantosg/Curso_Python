#Um professor quer sortear um dos seus quatro alunos para apagar o quadro.
#Faça um programa que ajude ele, lendo o nome deles e escrevendo o nome do escolhido.

import random

aluno_1 = input('Digite o primeiro nome: ')
aluno_2 = input('Digite o segundo nome: ')
aluno_3 = input('Digite o terceiro nome: ')
aluno_4 = input('Digite o quarto nome: ')

lista = [aluno_1, aluno_2, aluno_3, aluno_4]
sorteado = random.choice(lista) #O modo choice sortea os nomes dentro da lista.

print('O aluno sorteado foi: {}'.format(sorteado))