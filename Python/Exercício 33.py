verde = '\033[1;32m'
limpa = '\033[m'
a = int(input('Digite o 1º número: '))
b = int(input('Digite o 2º número: '))
c = int(input('Digite o 3º número: '))
menor = a
if b < a and b < c:
    menor = b
if c < a and c < b:
    menor = c
print(f'{verde}{menor}{limpa} é o menor valor.')
maior = a
if b > a and b > c:
    maior = b
if c > a and c > b:
    maior = c
print(f'{verde}{maior}{limpa} é o maior valor.')
