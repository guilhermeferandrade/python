import random
n1 = input('Primeiro nome: ')
n2 = input('Segundo nome: ')
n3 = input('Terceiro nome: ')
n4 = input('Quarto nome: ')
lista = [n1, n2, n3, n4]
ordem = random.shuffle(lista)
print(f'A ordem de apresentacao: \n\033[32m{lista}\033[m.')