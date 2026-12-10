cyan = '\033[1;36m'
limpa = '\033[m'
cidade = str(input('Digite o nome de uma cidade: ')).strip().upper()
print(f'Sua cidade começa com a palavra SANTO? {cyan}{cidade[:5] == 'SANTO'}{limpa}.')
