num = int(input('Digite um valor em metros: '))
print(f'\033[30m{num}\033[m em centimetros eh: \033[32m{num * 100:.0f}\033[mcm')
print(f'\033[30m{num}\033[m em milimetros eh: \033[32m{num * 1000:.0f}\033[mmm')