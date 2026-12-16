roxo = '\033[1;35m'
limpa = '\033[m'
contador = 0
soma = 0
for num in range(1, 501, 2):
    if num % 3 == 0:
        contador = contador + 1
        # contador += 1
        soma = soma + num
        # soma += num
print(f'A soma de todos os {roxo}{contador}{limpa} valores solicitados é igual a {roxo}{soma}{limpa}.')
