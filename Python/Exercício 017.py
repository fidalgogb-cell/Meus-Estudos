roxo = '\033[1;35m'
limpa = '\033[m'
from math import hypot
ca = float(input('Digite o valor do cateto adjacente: '))
co = float(input('Digite o valor do cateto oposto: '))
hi = hypot(ca,co)
print(f'A hipotenusa vale {roxo}{hi:.2f}{limpa}.')
# from math import sqrt
# ca = float(input('Digite o valor do cateto adjacente: '))
# co = float(input('Digite o valor do cateto oposto: '))
# hi = sqrt(ca ** 2 + co ** 2)
# print(f'A hipotenusa vale {hi:.2f}.')
