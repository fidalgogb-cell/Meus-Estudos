amarelo = '\033[1;33m'
limpa = '\033[m'
x = float(input('Digite um valor em metros: '))
cm = x * 100
mm = x * 1000
km = x / 1000
print(f'O valor de {x} em metros equivale a {amarelo}{cm}{limpa} em centímetros, {amarelo}{mm}{limpa} em milímetros', end=' ')
print(f'e {amarelo}{km}{limpa} em quilômetros.')
