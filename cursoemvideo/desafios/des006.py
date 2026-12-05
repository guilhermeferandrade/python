num = int(input('Digite um numero: '))
print(f'Dobro de \033[30m{num}\033[m: \033[32m{num * 2}\033[m')
print(f'Triplo de \033[30m{num}\033[m: \033[32m{num * 3}\033[m')
print(f'Raiz quadrada de \033[30m{num}\033[m: \033[32m{num ** (1/2):.2f}\033[m')