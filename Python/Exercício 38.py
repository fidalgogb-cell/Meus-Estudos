amarelo = '\033[1;33m'
limpa = '\033[m'
num1 = int(input('Digite o 1º número: '))
num2 = int(input('Digite o 2º número: '))
if num1 > num2:
    print(f'{amarelo}{num1}{limpa} é maior que {amarelo}{num2}{limpa}.')
elif num2 > num1:
    print(f'{amarelo}{num2}{limpa} é maior que {amarelo}{num1}{limpa}.')
else:
    print(f'{amarelo}Os números digitados são iguais.')
