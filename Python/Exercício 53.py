vermelho = '\033[1;31m'
verde = '\033[1;32m'
limpa = '\033[m'
frase = str(input('Digite uma frase: ')).strip().upper()
palavras = frase.split()
junto = ''.join(palavras)
# inverso = junto[::-1]
inverso = ''
for letra in range(len(junto) - 1, -1, -1):
    inverso += junto[letra]
print(f'O inverso de {junto} é {inverso}.')
if inverso == junto:
    print(f'{verde}Temos um palíndromo!')
else:
    print(f'{vermelho}A frase digitada não é um palíndromo!')
