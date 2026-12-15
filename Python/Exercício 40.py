vermelho = '\033[0;31m'
verde = '\033[1;32m'
amarelo = '\033[1;33m'
limpa = '\033[m'
nota1 = float(input('Digite a 1º nota: '))
nota2 = float(input('Digite a 2º nota: '))
media = (nota1 + nota2) / 2
print(f'A média da(o) aluna(o) foi {amarelo}{media:.1f}{limpa}.')
if media < 5:
    print(f'{vermelho}Aluna(o) reprovada(o)!')
elif 5 <= media <= 6.9:
    print(f'{amarelo}Aluna(o) em recuperação!')
else:
    print(f'{verde}Aluna(o) aprovada(o)!')
