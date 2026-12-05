dia = int(input('Quantos dias alugados? '))
km = float(input('Quantos Km rodados? '))
pago = (dia * 60) + (km * 0.15)
print(f'Valor a pagar: R$\033[32m{pago:.2f}\033[m.')