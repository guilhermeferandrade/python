num = int(input('Digite um numero de 0 ate 9999: '))
u = num // 1 % 10
d = num // 10 % 10
c = num // 100 % 10
m = num // 1000 % 10
print(f'Unidade: \033[31m{u}\033[m.')
print(f'Dezena: \033[32m{d}\033[m.')
print(f'Centena: \033[33m{c}\033[m.')
print(f'Milhar: \033[34m{m}\033[m.')