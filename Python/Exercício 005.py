verde = '\033[1;32m'
limpa = '\033[m'
x = int(input('Digite um número inteiro: '))
sucessor = x + 1
antecessor = x - 1
print(f'O sucessor de {x} é {verde}{sucessor}{limpa}.')
print(f'O antecessor de {x} é {verde}{antecessor}{limpa}.')
