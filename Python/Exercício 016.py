roxo = '\033[1;35m'
limpa = '\033[m'
from math import trunc
x = float(input('Digite um número real: '))
print(f'O valor inteiro de {x} é: {roxo}{trunc(x)}{limpa}.')
# import math
# x = float(input('Digite um número real: '))
# print(f'O valor inteiro de {x} é: {math.trunc(x)}.)
# ou
# x = float(input('Digite um número real: '))
# print(f'O valor inteiro de {x} é: {int(x)}.')
