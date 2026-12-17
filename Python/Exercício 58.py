verde = '\033[1;32m'
amarelo = '\033[1;33m'
limpa = '\033[m'
from random import randint
x = randint(0,10)
print('Vou pensar em um número entre 0 e 10...Tente adivinhar...')
acertou = False
contador = 0
while not acertou:
    y = int(input('Em qual número eu pensei? '))
    contador += 1
    if x == y:
        acertou = True
    else:
        if y < x:
            print(f'{amarelo}Mais... Tente novamente!{limpa}')
        elif y > x:
            print(f'{amarelo}Menos... Tente novamente!{limpa}')
print(f'{verde}Você acertou com {contador} tentativa(s)!')
