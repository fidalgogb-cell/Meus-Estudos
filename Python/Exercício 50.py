roxo = '\033[1;35m'
limpa = '\033[m'
soma = 0
contador = 0
for c in range (1, 7):
    num = int(input('Digite um número inteiro: '))
    if num % 2 == 0:
        soma += num
        contador += 1
print(f'Você informou {roxo}{contador}{limpa} número(s) par(es) e a soma é igual a {roxo}{soma}{limpa}.')
