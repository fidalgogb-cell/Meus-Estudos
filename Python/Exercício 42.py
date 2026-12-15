vermelho = '\033[1;31m'
azul = '\033[1;34m'
limpa = '\033[m'
segmento1 = float(input('1º segmento: '))
segmento2 = float(input('2º segmento: '))
segmento3 = float(input('3º segmento: '))
if segmento1 < segmento2 + segmento3 and segmento2 < segmento1 + segmento3 and segmento3 < segmento1 + segmento2:
    print('É possivel formar um triângulo', end=' ')
    if segmento1 == segmento2 == segmento3:
        print(f'{azul}equilátero{limpa}: todos os lados são iguais.')
    elif segmento1 == segmento2 or segmento1 == segmento3 or segmento2 == segmento3:
        print(f'{azul}isósceles{limpa}: dois lados são iguais.')
    else:
    # elif segmento1 != segmento2 != segmento3 != segmento1:
        print(f'{azul}escaleno{limpa}: todos os lados são diferentes.')
else:
    print(f'{vermelho}Não é possivel formar um triângulo.')
