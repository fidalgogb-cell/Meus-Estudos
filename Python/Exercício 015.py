azul = '\033[1;34m'
limpa = '\033[m'
dias = int(input('Por quantos dias o carro ficou alugado? '))
quantidade = float(input('Qual foi a quantidade de quilômetros percorridos? '))
# R$ 60 por dia e R$ 0.15 por quilômetro
total = (dias * 60) + (quantidade * 0.15)
print(f'O total a pagar é de {azul}R$ {total:.2f}{limpa}.')
