verde = '\033[1;32m'
limpa = '\033[m'
sexo = str(input('Sexo: [F/M] ')).strip().upper()[0]
while sexo != 'F' and sexo != 'M':
    sexo = str(input('Dados inválidos. Sexo: [F/M] ')).strip().upper()[0]
print(f'Sexo {verde}{sexo}{limpa} registrado com sucesso!')
