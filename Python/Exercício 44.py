vermelho = '\033[1;31m'
azul = '\033[1;34m'
limpa = '\033[m'
print(f'{azul}{' LOJAS GUANABARA ':-^40}{limpa}')
valor = float(input('Qual é o valor total das compras? R$ '))
print('''Escolha uma forma de pagamento:
[1] À vista em dinheiro ou cheque.
[2] À vista no cartão.
[3] 2x no cartão.
[4] 3x ou mais no cartão.''')
escolha = int(input('Digite sua opção: '))
if escolha == 1:
    novo = valor - (valor * 10 / 100)
    print(f'Com 10% de desconto, a compra custará {azul}R$ {novo:.2f}{limpa}.')
elif escolha == 2:
    novo = valor - (valor * 5 / 100)
    print(f'Com 5% de desconto, a compra custará {azul}R$ {novo:.2f}{limpa}.')
elif escolha == 3:
    parcela = valor / 2
    print(f'A compra será parcelada em {azul}2x{limpa} de {azul}R$ {parcela:.2f}{limpa}, sem juros.')
elif escolha == 4:
    novo = valor + (valor * 20 / 100)
    num = int(input('Quantas parcelas? '))
    parcela = novo / num
    print(f'Com 20% de juros, o produto custará {azul}R$ {novo:.2f}{limpa} e sua compra será parcelada em {azul}{num}x{limpa} de {azul}R$ {parcela:.2f}{limpa}.')
else:
    print(f'{vermelho}Opção inválida! Tente novamente.')
