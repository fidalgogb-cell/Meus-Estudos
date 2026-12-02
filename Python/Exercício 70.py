soma = 0
lista = ''
while True:
    produto = str(input('Produto: '))
    valor = float(input('R$ '))
    if valor > 1000:
        if lista == '':
            lista = produto
        else:
            lista += ', ' + produto
    soma += valor
    escolha = str(input('Deseja continuar cadastrando? [S/N] ')).strip().upper()[0]
    while escolha not in 'SN':
        escolha = str(input('Deseja continuar cadastrando? [S/N] ')).strip().upper()[0]
    if escolha == 'N':
        break
print(f'O valor total é de R$ {soma:.2f}')
print(f'Produtos que custam mais de R$ 1.000: {lista}')
