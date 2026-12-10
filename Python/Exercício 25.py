cyan = '\033[1;36m'
limpa = '\033[m'
nome = str(input('Digite o seu nome completo: ')).strip().upper()
print(f'Seu nome contém SILVA? {cyan}{'SILVA' in nome}{limpa}.')
