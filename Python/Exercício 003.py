n1 = int(input('Digite um número: '))
n2 = int(input('Digite outro número: '))
soma = n1 + n2
# dicionário de cores
cores = {'verde':'\033[1;32m', 'limpa':'\033[m'}
print(f'A soma de {cores["verde"]}{n1}{cores["limpa"]} e {cores["verde"]}{n2}{cores["limpa"]} é igual a {cores["verde"]}{soma}{cores["limpa"]}.')
