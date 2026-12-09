azul = '\033[1;34m'
limpa = '\033[m'
preco = float(input('Qual é o preço do produto? R$ '))
desconto = preco * 5 / 100
novopreco = preco - desconto
print(f'Com 5% de desconto, o produto passará a custar {azul}R$ {novopreco:.2f}{limpa}.')
