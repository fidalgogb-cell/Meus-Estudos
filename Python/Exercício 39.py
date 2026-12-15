amarelo = '\033[1;33m'
limpa = '\033[m'
from datetime import date
sexo = int(input('''[1] Feminino
[2] Masculino
Sua escolha: '''))
if sexo == 1:
    print(f'{amarelo}Pessoas que se identificam com sexo feminino não precisam se alistar.')
else:
    nascimento = int(input('Digite o ano do seu nascimento: '))
    atual = date.today().year
    idade = atual - nascimento
    print(f'Quem nasceu em {amarelo}{nascimento}{limpa} completa {idade} ano(s) em {atual}.')
    if idade < 18:
        saldo = 18 - idade
        print(f'Falta(m) {amarelo}{saldo}{limpa} ano(s) para o seu alistamento.')
        alistamento = atual + saldo
        print(f'O seu alistamento será em {amarelo}{alistamento}{limpa}.')
    elif idade == 18:
        print(f'{amarelo}Você tem que se alistar imediatamente!')
    else:
        saldo = idade - 18
        print(f'Você já deveria ter se alistado há {amarelo}{saldo}{limpa} ano(s).')
        alistamento = atual - saldo
        print(f'O seu alistamento foi em {amarelo}{alistamento}{limpa}.')
