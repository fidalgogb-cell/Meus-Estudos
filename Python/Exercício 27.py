vermelho = '\033[1;31m'
limpa = '\033[m'
nome = str(input('Digite o seu nome completo: ')).strip()
lista = nome.split()
print(f'Seu primeiro nome é {vermelho}{lista[0]}{limpa}.')
print(f'Seu último nome é {vermelho}{lista[len(lista) - 1]}{limpa}.')
# print(f'Seu último nome é {vermelho}{lista[-1]}{limpa}.')
