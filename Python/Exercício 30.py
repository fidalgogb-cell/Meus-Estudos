vermelho = '\033[1;31m'
limpa = '\033[m'
num = int(input('Digite um número qualquer: '))
resultado = num % 2
if resultado == 0:
    print(f'O número {vermelho}{num}{limpa} é {vermelho}par{limpa}.')
else:
    print(f'O número {vermelho}{num}{limpa} é {vermelho}ímpar{limpa}.')
