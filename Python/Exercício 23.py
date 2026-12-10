cyan = '\033[1;36m'
limpa = '\033[m'
bold = '\033[1m'
num = int(input('Digite um número de 0 até 9999: '))
unid = num // 1 % 10
dez = num // 10 % 10
cent = num // 100 % 10
mil = num // 1000 % 10
print(f'Analisando o número {bold}{num}{limpa}.')
print(f'Unidade: {cyan}{unid}{limpa}.')
print(f'Dezena: {cyan}{dez}{limpa}.')
print(f'Centena: {cyan}{cent}{limpa}.')
print(f'Milhar: {cyan}{mil}{limpa}.')
