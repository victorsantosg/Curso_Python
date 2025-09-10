#Crie um programa que faça o  computador jogar Jokenpô com você.
import random

from time import sleep

print('Vamos jogar jokenpô??')
sleep(2)
print('Escolha sua jogada: ')
jogador = int(input('1 - Pedra \n2 - Papel \n3 - Tesoura \nJogada: '))
print('Pedra, Papel, Tesoouraaa...')
sleep(1)

computador = random.randint(1, 3)

if jogador == 1 and computador == 2:
    print('Papel ganha da Pedra, você perdeu! \nComputador: {} Jogador: {}'.format(computador, jogador))
elif jogador == 1 and computador == 3:
    print('Tesoura ganha do Papel, você ganhou!!! \nComputador: {} Jogador: {}'.format(computador, jogador))
elif jogador == 1 and computador == 1:
    print('Deu empate. hahah \nComputador: {} Jogador: {}'.format(computador, jogador))
if jogador == 2 and computador == 1:
    print('Papel ganha da Pedra, você ganhou!!! \nComputador: {} Jogador: {}'.format(computador, jogador))
elif jogador == 3 and computador == 1:
    print('Tesoura ganha do Papel, você perdeu! \nComputador: {} Jogador: {}'.format(computador, jogador))
elif jogador == 2 and computador == 2:
    print('Deu empate. hahah \nComputador: {} Jogador: {}'.format(computador, jogador))

#--------------------------------------------------------------------------------------------------------#
#--------------------------------------------------------------------------------------------------------#

import random

def jogar_jokenpo():
    opcoes = ["pedra", "papel", "tesoura"]

    while True:
        escolha_jogador = input("Escolha pedra, papel ou tesoura (ou 'sair' para terminar): ").lower()

        if escolha_jogador == 'sair':
            print("Fim de jogo!")
            break

        if escolha_jogador not in opcoes:
            print("Jogada inválida. Tente novamente.")
            continue

        escolha_computador = random.choice(opcoes)
        print('JO')
        sleep(1)
        print('KEN')
        sleep(1)
        print('PO!!!')
        print(f"\nVocê escolheu: {escolha_jogador}")
        print(f"Computador escolheu: {escolha_computador}")

        if escolha_jogador == escolha_computador:
            print("Empate!")
        elif (escolha_jogador == "pedra" and escolha_computador == "tesoura") or \
             (escolha_jogador == "papel" and escolha_computador == "pedra") or \
             (escolha_jogador == "tesoura" and escolha_computador == "papel"):
            print("Você venceu!")
        else:
            print("Computador venceu!")

jogar_jokenpo()