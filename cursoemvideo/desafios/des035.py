print('-=' * 20)
print('Analisador de Triangulos')
print('-=' * 20)
a = float(input('Primeiro segmento: '))
b = float(input('Segundo segmento: '))
c = float(input('Terceiro segmento: '))
if a + b > c and a + c > b and b + c > a:
    print('\033[32mOs segmentos podem formar um triangulo!\033[m')
else:
    print('\033[31mOs segmentos nao podem formar um triangulo!\033[m')
    