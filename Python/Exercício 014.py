azul = '\033[1;34m'
limpa = '\033[m'
celsius = float(input('Digite a temperatura em °C: '))
fahrenheit = celsius * 9 / 5 + 32
# não precisa usar () por causa da ordem de precedência
print(f'{celsius} °C → {azul}{fahrenheit}{limpa} °F.')
