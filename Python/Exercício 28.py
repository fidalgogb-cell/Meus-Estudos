vermelho = '\033[1;31m'
verde = '\033[1;32m'
limpa = '\033[m'
from random import randint
from time import sleep
pc = randint(1,5)
print('Vou pensar em um número entre 1 e 5...Tente adivinhar...')
jogador = int(input('Em qual número eu pensei? '))
print('PROCESSANDO...')
sleep(2)
if pc==jogador:
    print(f'{verde}Você acertou!')
else:
    print(f'{vermelho}Você errou!{limpa} Eu tinha pensado no número {pc}...')
print('Fim de jogo!')
