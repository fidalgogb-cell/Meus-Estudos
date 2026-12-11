vermelho = '\033[1;31m'
verde = '\033[1;32m'
limpa = '\033[m'
velocidade = float(input('Qual é a velocidade do carro? '))
if velocidade > 80:
    print(f'{vermelho}Você foi multado!{limpa} O limite permitido é de 80km/h.')
    multa = (velocidade - 80) * 7
    print(f'Você deve pagar uma multa de {vermelho}R$ {multa:.2f}{limpa}.')
print(f'{verde}Tenha um bom dia! Dirija com segurança!')
