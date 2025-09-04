#converta uma temperatura de °C graus celcius para °F fahrenheit

C = float(input('Digite a temperatura em Graus Celsius: º'))

F = (C * 1.8) + 32

print('Temperatura em Grau Celsius: {:.2f}°C \nTemperatura em Fahrenheit: {:.2f}°F!'.format(C, F))