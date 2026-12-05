from datetime import date
ano = int(input("Que ano quer analisar? Coloque 0 para analisar o ano atual: "))
if ano == 0:
    ano = date.today().year
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print(f'O ano \033[32m{ano}\033[m \033[32meh bissexto\033[m.')
else:
    print(f'O ano \033[32m{ano}\033[m \033[31mnao eh bissexto\033[m.')