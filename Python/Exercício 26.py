vermelho = '\033[1;31m'
limpa = '\033[m'
frase = str(input('Digite uma frase: ')).strip().upper()
print(f'A letra {vermelho}A{limpa} aparece {vermelho}{frase.count('A')} vezes{limpa} nessa frase.')
print(f'A primeira letra {vermelho}A{limpa} aparece na posição {vermelho}{frase.find('A')+1}{limpa}.')
print(f'A última letra {vermelho}A{limpa} aparece na posição {vermelho}{frase.rfind('A')+1}{limpa}.')
