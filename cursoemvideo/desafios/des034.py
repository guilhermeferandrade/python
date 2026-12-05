sal = float(input('Digite o salario do funcionario? R$'))   
if sal <= 1250.00:
    novosal = sal + (sal * 15 / 100)
    print('\033[32mO aumento foi de 15%.\033[m')
else:
    novosal = sal + (sal * 10 / 100)
    print('\033[36mO aumento foi de 10%.\033[m')
print(f'O salario do funcionario era R$\033[33m{sal:.2f}\033[m e com o aumento foi para R$\033[31m{novosal:.2f}\033[m.')