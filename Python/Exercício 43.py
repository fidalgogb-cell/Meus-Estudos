vermelho = '\033[1;31m'
verde = '\033[1;32m'
azul = '\033[1;34m'
limpa = '\033[m'
peso = float(input('Digite o seu peso em quilogramas: '))
altura = float(input('Digite a sua altura em metros: '))
imc = peso / (altura ** 2)
print(f'O seu imc é igual a {azul}{imc:.1f}{limpa}:', end=' ')
if imc < 18.5:
    print(f'{vermelho}Você está abaixo do peso ideal!')
elif 18.5 <= imc < 25:
    print(f'{verde}Você está no peso ideal!')
elif 25 <= imc < 30:
    print(f'{vermelho}Você está com sobrepeso!')
elif 30 <= imc < 40:
    print(f'{vermelho}Você está com obesidade!')
# else:
elif imc >= 40:
    print(f'{vermelho}Você está com obesidade mórbida!')
