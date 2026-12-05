import math
ang = float(input('Digite um angulo: '))
seno = math.sin(math.radians(ang))
cosseno = math.cos(math.radians(ang))
tange= math.tan(math.radians(ang))
print(f'O seno eh de \033[32m{seno:.2f}\033[m \no cosseno eh de \033[34m{cosseno:.2f}\033[m \ne a tangente eh de \033[35m{tange:.2f}\033[m.')