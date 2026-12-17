verde = '\033[1;32m'
limpa = '\033[m'
somaidade = 0
maisvelho = 0
nomemaisvelho = ''
contador = 0
for pessoa in range(1, 5):
    nome = str(input(f'Digite o nome da {pessoa}ª pessoa: ')).strip()
    idade = int(input(f'Digite a idade da {pessoa}ª pessoa: '))
    sexo = str(input('Sexo [F/M]: ')).strip().upper()
    somaidade += idade
    if sexo == 'M' and idade > maisvelho:
        maisvelho = idade
        nomemaisvelho = nome
    elif sexo == 'F' and idade < 20:
        contador += 1
media = somaidade / 4
print(f'A média de idade do grupo é de {verde}{media}{limpa} anos.')
print(f'O homem mais velho do grupo se chama {verde}{nomemaisvelho}{limpa} e tem {verde}{maisvelho}{limpa} anos.')
print(f'Existe(m) {verde}{contador}{limpa} mulher(es) com menos de 20 anos no grupo.')
