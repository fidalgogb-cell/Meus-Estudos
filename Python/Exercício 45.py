vermelho = '\033[1;31m'
verde = '\033[1;32m'
amarelo = '\033[1;33m'
azul = '\033[1;34m'
limpa = '\033[m'
from random import randint
from time import sleep
itens = ('pedra', 'papel', 'tesoura')
pc = randint(0, 2)
print('''Jokenpô: Eu vou escolher entre pedra, papel ou tesoura...
E você? Qual você escolhe:
[0] pedra
[1] papel
[2] tesoura''')
escolha = int(input('Escolha: '))
if escolha not in (0, 1, 2):
    print(f'{amarelo}Opção inválida! Tente novamente.{limpa}')
else:
    print('Jo')
    sleep(1)
    print('ken')
    sleep(1)
    print('pô!')
    sleep(1)
    print(f'O computador escolheu {azul}{itens[pc]}{limpa} e você escolheu {azul}{itens[escolha]}{limpa}...')
    if pc == 0:
        if escolha == 0:
            print(f'{azul}O jogo empatou!')
        elif escolha == 1:
            print(f'Papel embrulha pedra! {verde}Você ganhou!')
        elif escolha == 2:
            print(f'Pedra amassa tesoura! {vermelho}O computador ganhou!')
    elif pc == 1:
        if escolha == 0:
            print(f'Papel embrulha pedra! {vermelho}O computador ganhou!')
        elif escolha == 1:
            print(f'{azul}O jogo empatou!')
        elif escolha == 2:
            print(f'Tesoura corta papel! {verde}Você ganhou!')
    elif pc == 2:
        if escolha == 0:
            print(f'Pedra amassa tesoura! {verde}Você ganhou!')
        elif escolha == 1:
            print(f'Tesoura corta papel! {vermelho}O computador ganhou!')
        elif escolha == 2:
            print(f'{azul}O jogo empatou!')
