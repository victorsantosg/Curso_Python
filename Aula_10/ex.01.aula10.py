#Escreva um programa que faça o computador "pensar" em um número interio entre 0 e 5 e peça
#para o usuário tentar descobrir qual foi o número escolhido pelo computador.
#O programa deverá escrever na tela se o usuário venceu ou perdeu.
import random
from time import sleep

computador = random.randint(0, 10)

jogador = int(input('Digite um número entre 0 e 10: '))

print("PROCESSANDO...")
sleep(2)
if jogador == computador:
    print('Meus parabéns, você acertou! Eu realmente pensei no número {}!!!!!!!!'.format(jogador))
else:
    print('Que pena, você errou! Eu pensei no numero {} e não no número {}...'.format(computador, jogador))