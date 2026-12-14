vermelho = '\033[0;31m'
verde = '\033[1;32m'
limpa = '\033[m'
segmento1 = float(input('1º segmento: '))
segmento2 = float(input('2º segmento: '))
segmento3 = float(input('3º segmento: '))
if segmento1 < segmento2 + segmento3 and segmento2 < segmento1 + segmento3 and segmento3 < segmento1 + segmento2:
    print(f'{verde}É possivel formar um triângulo.')
else:
    print(f'{vermelho}Não é possivel formar um triângulo.')
