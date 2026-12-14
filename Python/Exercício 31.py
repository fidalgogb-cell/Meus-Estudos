verde = '\033[1;32m'
limpa = '\033[m'
distancia = float(input('Qual é a distância em quilômetros? '))
if distancia <= 200:
    valor = distancia * 0.50
else:
    valor = distancia * 0.45
# valor = distancia * 0.50 if distancia <= 200 else distancia * 0.45
print(f'O valor da passagem será: {verde}R$ {valor:.2f}{limpa}.')
