nota50 = 50
nota20 = 20
nota10 = 10
nota1 = 1
cont50 = cont20 = cont10 = cont1 = 0
saque = int(input('Quanto você gostaria de sacar? R$ '))
valorinicial = saque
while True:
    if saque >= nota50:
        cont50 += 1
        saque -= nota50
    elif saque >= nota20:
        cont20 += 1
        saque -= nota20
    elif saque >= nota10:
        cont10 += 1
        saque -= nota10
    elif saque >= nota1:
        cont1 += 1
        saque -= nota1
    if saque == 0:
        break
print(f'Para sacar R$ {valorinicial}, você precisará de:')
if cont50 > 0:
    print(f'{cont50} nota(s) de R$ 50,00.')
if cont20 > 0:
    print(f'{cont20} nota(s) de R$ 20,00.')
if cont10 > 0:
    print(f'{cont10} nota(s) de R$ 10,00.')
if cont1 > 0:
    print(f'{cont1} nota(s) de R$ 1,00.')
