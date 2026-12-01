contidade = contmasc = contfemidade = 0
while True:
    idade = int(input('Idade: '))
    sexo = ' '
    while sexo not in 'FM':
        sexo = str(input('Sexo: [F/M] ')).strip().upper()[0]
    if idade > 18:
        contidade += 1
    if sexo == 'M':
        contmasc += 1
    if sexo == 'F' and idade < 20:
        contfemidade += 1
    escolha = ' '
    while escolha not in 'SN':
        escolha = str(input('Deseja continuar cadastrando? [S/N] ')).strip().upper()[0]
    if escolha == 'N':
        break
print(f'Foram cadastradas {contidade} pessoa(s) com mais de 18 anos.')
print(f'Foram cadastrados {contmasc} pessoa(s) do sexo masculino.')
print(f'Foram cadastradas {contfemidade} pessoa(s) do sexo feminino com menos de 20 anos.')
