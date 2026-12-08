verde = '\033[1;32m'
limpa = '\033[m'
# funções bulit-in
x = input('Digite algo: ')
tp = type(x)
# métodos
n = x.isnumeric()
a = x.isalpha()
an = x.isalnum()
u = x.isupper()
l = x.islower()
c = x.istitle()
s = x.isspace()
print(f'O tipo primitivo é: {verde}{tp}{limpa}.')
print(f'É numérico? {verde}{n}{limpa}.')
print(f'É alfabético? {verde}{a}{limpa}.')
print(f'É alfanumérico? {verde}{an}{limpa}.')
print(f'Está em maiúscula? {verde}{u}{limpa}.')
print(f'Está em minúscula? {verde}{l}{limpa}.')
print(f'Está capitalizada? {verde}{c}{limpa}.')
print(f'Só tem espaços? {verde}{s}{limpa}.')
