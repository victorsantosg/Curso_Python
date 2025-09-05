frase = 'Curso em Vídeo Python'
print('-'*50)
print(frase)
print('-'*50)
#Começando a fatiar a frase
print(frase[3:13]) #A contagem começa a partir da posição 3 e vai até a posição 12, a 13 é desconsiderada.
print('-'*50)
print(frase[:14]) #Aqui ele vai contar da posição inicial até a posição 14(lembrando que a 14 é desconsiderada).
print('-'*50)
print(frase[13:]) #Aqui será da posição 13 até o final
print('-'*50)
print(frase[1:15:2]) #Aqui ele irá pular de 2 em duas posições da 1 a 15.
print('-'*50)
print(frase.count('o')) #Ele vai contar quantas letras 'o' existem na frase.
print('-'*50)
print(frase.upper().count('O')) #Ele vai contar quantos 'O' foram transformados em maiusculos na frase.
print('-'*50)
print(len(frase.strip())) #Len -> Para saber o tamanho da frase. Strip -> Remove os espaços entre as frases.
print('-'*50)
print(frase.replace('Python','Dragon Ball')) #Ele vai substituir nessa
# instancia a palavra Python em toda a frase por Dragon Ball. Mas para mudar de fato, eu teria que atribuir como mostrado
#no exemplo abaixo.
print(frase) #Aqui não mudou pois eu não atribuí a variável original.
print('-'*50)
frase = frase.replace('Python', 'Dragon Ball')
print(frase) #Aqui a palavra foi mudada pois atribui a mudança a variável original.
print('-'*50)
print(frase.lower().find('vídeo')) #Aqui ele encontra a posição onde a palavra 'vídeo' foi transformada em minusculo.
print('-'*50)
print(frase.split())#Ele cria uma lista com seperador de espaços.
dividido = frase.split()
print(dividido[0]) #Aqui ele vai me mostrar a primeira palavra da lista.
print(dividido[2] [3]) #Aqui ele vai pegar o dividido 2 que é Vídeo e vai me dar a terceira letra.
print('-'*50)