soma = menor = cont = contmil = 0
lista = maisbarato = ''
while True:
    produto = str(input('Produto: '))
    valor = float(input('R$ '))
    cont += 1
    if cont == 1 or valor < menor:
        menor = valor
        maisbarato = produto
    if valor > 1000:
        contmil += 1
        if lista == '':
            lista = produto
        else:
            lista += ', ' + produto
    soma += valor
    escolha = ' '
    while escolha not in 'SN':
        escolha = str(input('Deseja continuar cadastrando? [S/N] ')).strip().upper()[0]
    if escolha == 'N':
        break
print(f'O valor total da compra é de R$ {soma:.2f}')
if lista == '':
    print('Nenhum produto cadastrado custa mais de R$ 1.000')
else:
    print(f'{contmil} produto(s) custa(m) mais de R$ 1.000: {lista}.')
print(f'O produto mais barato foi: {maisbarato}, que custou R$ {menor:.2f}')
