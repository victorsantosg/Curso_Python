#Leia o peso e a altura de uma pessoa, calcule seu IMC e mostre seu status, de acordo com a tabela abaixo:
#-Abaixo de 18.5: Abaixo do Peso
#-Entre 18.5 e 25: Peso Ideal.
#-25 até 30: Sobrepeso.
#-30 até 40: Obesidade.
#-Acima de 40: Obesidade Morbida.

peso = float(input('Digite seu peso: '))
altura = float(input('Digite sua altura: '))

imc = peso / (altura ** 2)

if imc < 18.5:
    print('Abaixo do peso, seu IMC é: {:.1f}'.format(imc))
elif imc <= 25:
    print('Peso Ideal, seu IMC é: {:.1f}'.format(imc))
elif imc <=30:
    print('Sobrepeso, seu IMC é: {:.1f}'.format(imc))
elif imc <= 40:
    print('Obesidade, seu IMC é: {:.1f}'.format(imc))
elif imc > 40:
    print('Obesidade Mórbida, seu IMC é: {:.1f}'.format(imc))
