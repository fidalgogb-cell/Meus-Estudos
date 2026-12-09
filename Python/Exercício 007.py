amarelo = '\033[1;33m'
limpa = '\033[m'
n1 = float(input('Digite a 1ª nota: '))
n2 = float(input('Digite a 2ª nota: '))
media = (n1 + n2) / 2
print(f'A média é igual a {amarelo}{media:.2f}{limpa}.')
