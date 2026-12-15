vermelho = '\033[0;31m'
verde = '\033[1;32m'
amarelo = '\033[1;33m'
limpa = '\033[m'
imovel = float(input('Qual é o valor do imóvel? R$ '))
salario = float(input('Qual é o salário do comprador? R$ '))
anos = int(input('Em quantos anos você gostaria de financiar? '))
valor = imovel / (anos * 12)
print(f'O valor da prestação será de R$ {amarelo}{valor:.2f}{limpa}.')
if valor <= salario * 30 / 100:
    print(f'{verde}Empréstimo aprovado!')
else:
    print(f'{vermelho}Empréstimo negado!')
