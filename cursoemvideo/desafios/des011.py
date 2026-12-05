largura = float(input('Digite a largura da parede: '))
altura = float(input('Digite a altura da parede: '))
area = largura * altura
print(f'Sua parede tem a dimensao de \033[34m{largura}\033[0mx\033[34m{altura}\033[m e sua area eh de \033[32m{area}m²\033[m.')
print(f'Voce precisara de \033[32m{area / 2}\033[m litros de tinta para pintar essa parede.')