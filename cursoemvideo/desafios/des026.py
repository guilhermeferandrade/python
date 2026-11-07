frase = input('Digite uma frase qualquer: ').strip()
print(f'A letra "A" aparece {frase.upper().count('A')} vezes na frase')
print(f'A primeira ocorrencia da letra "A" nessa frase eh na {frase.upper().find('A') + 1}º posicao')
print(f'A ultima ocorrencia da letra "A" nessa frase eh na {frase.upper().rfind('A') + 1}º posicao')