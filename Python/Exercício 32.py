verde = '\033[1;32m'
limpa = '\033[m'
from datetime import date
ano = int(input('Qual é o ano você quer analisar? Digite [0] para o ano atual: '))
if ano == 0:
    ano = date.today().year
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print(f'O ano de {verde}{ano}{limpa} é bissexto.')
else:
    print(f'O ano de {verde}{ano}{limpa} não é bissexto.')
