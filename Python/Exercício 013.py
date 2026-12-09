azul = '\033[1;34m'
limpa = '\033[m'
salario = float(input('Qual é o valor do salário? R$ '))
aumento = salario * 15 / 100
novosalario = salario + aumento
print(f'Com 15% de aumento, o novo salário será de {azul}R$ {novosalario:.2f}{limpa}.')
