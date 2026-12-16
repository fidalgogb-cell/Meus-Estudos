vermelho = '\033[1;31m'
verde = '\033[1;32m'
amarelo = '\033[1;33m'
azul = '\033[1;34m'
limpa = '\033[m'
num = int(input('Digite um número inteiro: '))
total = 0
for c in range(1, num + 1):
    if num % c == 0:
        print(f'{amarelo}{c}{limpa}', end=' ')
        total += 1
    else:
        print(f'{amarelo}{c}{limpa}', end=' ')
print()
# print() pula para a linha de baixo
print(f'O número {azul}{num}{limpa} foi divisível em {azul}{total}{limpa} ocorrência(s).')
if total == 2:
    print(f'{verde}E por isso é um número primo!')
else:
    print(f'{vermelho}E por isso não é um número primo!')
