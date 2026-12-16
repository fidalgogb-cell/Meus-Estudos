roxo = '\033[1;35m'
limpa = '\033[m'
x = int(input('Digite um número inteiro: '))
print(f'{'-' * 20}')
print(f'A tabuada de {roxo}{x}{limpa} é:')
for y in range (1, 11):
    mult = x * y
    print(f'{x} x {y} = {mult}')
print(f'{'-' * 20}')
