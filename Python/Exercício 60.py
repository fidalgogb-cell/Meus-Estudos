verde = '\033[1;32m'
limpa = '\033[m'
# from math import factorial
# x = int(input('Digite um número para calcular o seu fatorial: '))
# f = factorial(x)
# print(f'O fatorial de {x} é igual a {f}.')
x = int(input('Digite um número para calcular o seu fatorial: '))
multiplicar = 1
print(f'Calculando o fatorial de {x}! =', end=' ')
while x > 0:
    print(f'{x}', end=' ')
    print('x' if x > 1 else '=', end=' ')
    multiplicar *= x
    x -= 1
print(f'{verde}{multiplicar}{limpa}')
# x = int(input('Digite um número para calcular o seu fatorial: '))
# multiplicar = 1
# for c in range(1, x + 1):
#    multiplicar *= c
# print(f'{x}! = {multiplicar}')
