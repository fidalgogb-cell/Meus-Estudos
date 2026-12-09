amarelo = '\033[1;33m'
limpa = '\033[m'
x = int(input('Digite um número: '))
dobro = x * 2
triplo = x * 3
# raiz = x ** (1 / 2)
raiz = pow (x,(1 / 2))
print(f'O dobro de {x} é {amarelo}{dobro}{limpa}.')
print(f'O triplo de {x} é {amarelo}{triplo}{limpa}.')
print(f'A raiz quadrada de {x} é {amarelo}{raiz:.2f}{limpa}.')
# :.2f mostra 2 casas decimais
