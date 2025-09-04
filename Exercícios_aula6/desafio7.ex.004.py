#Leia a largura e a altura de uma parede em metros. Calcule a área e a quantidade de tinta
# necessário para pintá-la, sabendo que cada litro de tinta, pinta uma área de 2m².

larg = float(input('Largura da parede: '))
alt = float(input('Altura da parede: '))

area = larg * alt

print('Sua parede tem a dimensão de {}m²x{}m² e sua área é de {}m²'.format(larg, alt, area))
tinta = area / 2
print('Para pintar essa parede será preciso: {} litros de tinta'.format(tinta))

