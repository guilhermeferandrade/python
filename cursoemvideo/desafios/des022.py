nome = str(input('Digite seu nome completo: '))
print(f'Seu nome com todas as letras maiusculas eh: {nome.upper()}')
print(f'Seu nome com todas as letras minusculas eh: {nome.lower()}')
print(f'Seu nome tem {len(nome.replace(" ", ""))} letras ao todo')
nome_div = nome.split()
print(f'Seu primeiro nome tem {len(nome_div[0])} letras')

