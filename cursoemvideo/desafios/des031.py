km = float(input("Digite a distancia da viagem em km: "))
if km <= 200:
    preco = km * 0.50
else:
    preco = km * 0.45
print(f'Voce esta prestes a fazer uma viagem de \033[34m{km:.1f}Km.\033[m')
print(f'E o preco da passagem eh de R$\033[32m{preco:.2f}\033[m')