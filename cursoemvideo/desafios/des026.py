frase = input('Digite uma frase qualquer: ').strip()
print(f'A letra "A" aparece \033[31m{frase.upper().count('A')}\033[m vezes na frase')
print(f'A primeira ocorrencia da letra "A" nessa frase eh na \033[32m{frase.upper().find('A') + 1}\033[mº posicao')
print(f'A ultima ocorrencia da letra "A" nessa frase eh na \033[36m{frase.upper().rfind('A') + 1}\033[mº posicao')