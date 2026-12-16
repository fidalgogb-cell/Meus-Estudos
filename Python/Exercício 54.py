vermelho = '\033[1;31m'
verde = '\033[1;32m'
limpa = '\033[m'
from datetime import date
atual = date.today().year
totalmaior = 0
totalmenor = 0
for pessoa in range(1, 8):
    nascimento = int(input(f'Digite o ano de nascimento da {pessoa}ª pessoa: '))
    if atual - nascimento >= 21:
        totalmaior += 1
    else:
        totalmenor += 1
print(f'Número de pessoas que já são maiores de 21 anos: {verde}{totalmaior}{limpa}.')
print(f'Número de pessoas que ainda não atingiram a maioridade: {vermelho}{totalmenor}{limpa}.')
