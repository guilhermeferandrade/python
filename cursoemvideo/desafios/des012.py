nome = input('Digite o nome do produto: ')
val = float(input('Digite o valor do produto: '))
print(f'O produto \033[35m{nome}\033[m com desconto de 5% no valor dele ficara com o preco de R$\033[32m{val - val * 5 / 100:.2f}\033[m')