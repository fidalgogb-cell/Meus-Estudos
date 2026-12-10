roxo = '\033[1;35m'
limpa = '\033[m'
from random import shuffle
nome1 = input('Digite o 1º nome: ')
nome2 = input('Digite o 2º nome: ')
nome3= input('Digite o 3º nome: ')
nome4 = input('Digite o 4º nome: ')
lista = [nome1, nome2, nome3, nome4]
shuffle(lista)
print(f'A ordem de apresentação será: {roxo}{lista}{limpa}.')
