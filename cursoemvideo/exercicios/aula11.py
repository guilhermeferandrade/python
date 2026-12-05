# print('\033[1;31;43mOla, Mundo!\033[m')

# a = 3
# b = 5
# print(f'Os valores sao \033[32m{a}\033[m e \033[31m{b}\033[m!!!')

nome = 'Guilherme'
cores = {'limpa': '\033[m',
        'azul': '\033[34m', 
        'amarelo': '\033[33m', 
        'pretoebranco': '\033[7;30m'}
print(f'Ola! Muito prazer em te conhecer, {cores["pretoebranco"]}{nome}{cores["limpa"]}!!!')