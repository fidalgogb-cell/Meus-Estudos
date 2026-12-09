amarelo = '\033[1;33m'
limpa = '\033[m'
real = float(input('Digite um valor em R$ '))
# 1 dólar equivale a 5.69 reais
dolar = real / 5.69
print(f'R$ {real} → US$ {amarelo}{dolar:.2f}{limpa}.')
