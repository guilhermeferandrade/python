nome = input('Digite o seu nome completo: ').strip()
print(f'Seu nome tem "Silva" nele? R: \033[32m{"SILVA" in nome.upper()}\033[m')