vermelho = '\033[1;31m'
verde = '\033[1;32m'
azul = '\033[1;34m'
limpa = '\033[m'
from time import sleep
x = int(input('Digite um valor: '))
y = int(input('Digite outro valor: '))
escolha = 0
while escolha != 5:
    print('''Menu: 
    [1] Somar
    [2] Multiplicar
    [3] Maior
    [4] Novos valores
    [5] Sair do programa''')
    escolha = int(input('Escolha uma das opções: '))
    if escolha == 1:
        somar = x + y
        print(f'{azul}{x} + {y} = {somar}{limpa}')
    elif escolha == 2:
        multiplicar = x * y
        print(f'{azul}{x} x {y} = {multiplicar}{limpa}')
    elif escolha == 3:
        if x > y:
            maior = x
            print(f'{azul}{x} > {y}{limpa}')
        elif y > x:
            maior = y
            print(f'{azul}{y} > {x}{limpa}')
        else:
            print(f'{azul}{x} = {y}{limpa}')
    elif escolha == 4:
        x = int(input('Digite um valor: '))
        y = int(input('Digite outro valor: '))
    elif escolha == 5:
        print(f'{azul}Finalizando...{limpa}')
        sleep(2)
    else:
        print(f'{vermelho}Opção inválida! Tente novamente!{limpa}')
print(f'{verde}Volte sempre!')
