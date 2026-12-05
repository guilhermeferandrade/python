nome = input('Digite seu nome completo: ')
nome_div = nome.split()
print(f'Seu primeiro nome eh: \033[36m{nome_div[0]}\033[m .')
print(f'Seu ultimo nome eh: \033[35m{nome_div[-1]}\033[m.')