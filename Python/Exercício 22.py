cyan = '\033[1;36m'
limpa = '\033[m'
nome = str(input('Digite o seu nome completo: ')).strip()
print(nome.lower())
print(nome.upper())
print(f'O seu nome completo contém {cyan}{len(nome) - nome.count(' ')}{limpa} caracteres.')
print(f'O seu primeiro nome contém {cyan}{nome.find(' ')}{limpa} caracteres.')
# print(len(nome.split()[0])))
