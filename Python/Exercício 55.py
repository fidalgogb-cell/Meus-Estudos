vermelho = '\033[1;31m'
verde = '\033[1;32m'
limpa = '\033[m'
maior = 0
menor = 0
for pessoa in range(1, 6):
    peso = float(input(f'Digite o peso da {pessoa}ª pessoa: '))
    if pessoa == 1:
        maior = peso
        menor = peso
    else:
        if peso > maior:
            maior = peso
        elif peso < menor:
            menor = peso
print(f'O maior peso digitado foi: {vermelho}{maior} Kg{limpa}.')
print(f'O menor peso digitado foi: {verde}{menor} Kg{limpa}.')
