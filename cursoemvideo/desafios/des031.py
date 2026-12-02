km = float(input("Digite a distancia da viagem em km: "))
if km <= 200:
    preco = km * 0.50
else:
    preco = km * 0.45
print(f'Voce esta prestes a fazer uma viagem de {km:.1f}Km.')
print(f'E o preco da passagem eh de R${preco:.2f}')