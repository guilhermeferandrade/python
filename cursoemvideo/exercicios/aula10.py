# nome = str(input('Qual eh seu nome? '))
# if nome == 'Guilherme':
#     print('Que nome lindo voce tem!')
# else: 
#     print('Seu nome é tão normal!')
# print(f'Bom dia, {nome}!')

n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))
m = (n1 + n2) / 2
print(f'A sua media foi {m:.1f}')
if m >= 6.0:
    print('Sua media foi boa! Parabens!')
else:
    print('Sua media foi ruim! Estude mais!')
# print('Parabens!' if m >= 6.0 else 'Estude mais!')