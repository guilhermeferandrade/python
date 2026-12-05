num = int(input('Digite um numero: '))
if num % 2 == 0:
    print(f'O numero \033[32m{num}\033[m eh \033[35mpar\033[m!')
else:
    print(f'O numero \033[32m{num}\033[m eh \033[35mimpar\033[m!')