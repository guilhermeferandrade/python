sal = float(input('Digite o salario do funcionario? R$'))   
if sal <= 1250.00:
    novosal = sal + (sal * 15 / 100)
    print('O aumento foi de 15%.')
else:
    novosal = sal + (sal * 10 / 100)
    print('O aumento foi de 10%.')
print(f'O salario do funcionario era R${sal:.2f} e com o aumento foi para R${novosal:.2f}.')