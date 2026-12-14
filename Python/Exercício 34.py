verde = '\033[1;32m'
limpa = '\033[m'
salario = float(input('Digite o valor do seu salário em R$ '))
if salario <= 1250:
    novosalario = salario + salario * 15 / 100
else:
    novosalario = salario + salario * 10 / 100
print(f'O seu novo salário será de {verde}R$ {novosalario:.2f}{limpa}.')
