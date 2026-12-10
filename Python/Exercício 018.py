roxo = '\033[1;35m'
limpa = '\033[m'
from math import radians, sin, cos, tan
angulo = int(input('Digite um ângulo em graus: '))
r = radians(angulo)
print(f'O seno vale {roxo}{sin(r):.2f}{limpa}, o cosseno vale {roxo}{cos(r):.2f}{limpa}', end=' ')
print(f'e a tangente vale {roxo}{tan(r):.2f}{limpa}.')
