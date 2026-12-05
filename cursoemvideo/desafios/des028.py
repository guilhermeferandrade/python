from random import randint
from time import sleep
num_pensado = randint(0, 5) # faz o computador "pensar"
print('-=-' * 20)
print('\033[36mVou pensar em um numero entre 0 e 5. Tente adivinhar...\033[m')
print('-=-' * 20)
num_chute = int(input('\033[35mEm que numero eu pensei?\033[m '))
print('\033[31mPROCESSANDO...\033[m')
sleep(3)
if num_chute == num_pensado:
    print('\033[32mParabens! Voce acertou!\033[m')
else:
    print(f'\033[33mO computador venceu! Ele pensou no numero\033[m \033[32m{num_pensado}\033[m \033[33me voce chutou o numero\033[m \033[31m{num_chute}\033[m.')