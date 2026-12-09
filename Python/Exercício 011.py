azul = '\033[1;34m'
limpa = '\033[m'
largura = float(input('Qual é a largura da parede? '))
altura = float(input('Qual é a altura da parede? '))
area = largura * altura
# 2 m² = 1 litro de tinta
quantidade = area / 2
print(f'A área da parede é de {azul}{area} m²{limpa}', end=' ')
print(f'e você vai precisar comprar {azul}{quantidade} litros{limpa} de tinta.')
