azul = '\033[1;34m'
limpa = '\033[m'
from datetime import date
nascimento = int(input('Digite o ano do seu nascimento: '))
ano = date.today().year
idade = ano - nascimento
if idade <= 9:
    print(f'A(o) atleta tem {azul}{idade}{limpa} ano(s) e pertence à categoria {azul}mirim{limpa}.')
elif idade <= 14:
    print(f'A(o) atleta tem {azul}{idade}{limpa} anos e pertence à categoria {azul}infantil{limpa}.')
elif idade <= 19:
    print(f'A(o) atleta tem {azul}{idade}{limpa} anos e pertence à categoria {azul}júnior{limpa}.')
elif idade <= 25:
    print(f'A(o) atleta tem {azul}{idade}{limpa} anos e pertence à categoria {azul}sênior{limpa}.')
else:
    print(f'A(o) atleta tem {azul}{idade}{limpa} anos e pertence à categoria {azul}master{limpa}.')
