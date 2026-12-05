vel = float(input('Qual a velocidade do carro? '))
multa = (vel - 80) * 7
if vel > 80:
    print('\033[31mVoce foi multado! Voce excedeu o limite de 80km/h\033[m.')
    print(f'\033[31mVoce deve pagar uma multa de R${multa:.2f}.\033[m')
print('\033[32mTenha um bom dia! Dirija com seguranca!\033[m')