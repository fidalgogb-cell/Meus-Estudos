amarelo = '\033[1;33m'
limpa = '\033[m'
num = int(input('Digite um número inteiro: '))
print('''Escolha uma das bases para conversão:
[1] Binário
[2] Octal
[3] Hexadecimal''')
escolha = int(input('Sua escolha: '))
if escolha == 1:
    print(f'{num} em decimal corresponde a {amarelo}{bin(num)[2:]}{limpa} em binário.')
elif escolha == 2:
    print(f'{num} em decimal corresponde a {amarelo}{oct(num)[2:]}{limpa} em octal.')
elif escolha == 3:
    print(f'{num} em decimal corresponde a {amarelo}{hex(num)[2:]}{limpa} em hexadecimal.')
else:
    print(f'{amarelo}Opção inválida! Tente novamente.')
