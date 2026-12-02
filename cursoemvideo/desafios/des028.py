from random import randint
from time import sleep
num_pensado = randint(0, 5) # faz o computador "pensar"
print('-=-' * 20)
print('Vou pensar em um numero entre 0 e 5. Tente adivinhar...')
print('-=-' * 20)
num_chute = int(input('Em que numero eu pensei? '))
print('PROCESSANDO...')
sleep(3)
if num_chute == num_pensado:
    print('Parabens! Voce acertou!')
else:
    print(f'O computador venceu! Ele pensou no numero {num_pensado} e voce chutou o numero {num_chute}.')