vel = float(input('Qual a velocidade do carro? '))
multa = (vel - 80) * 7
if vel > 80:
    print('Voce foi multado! Voce excedeu o limite de 80km/h')
    print(f'Voce deve pagar uma multa de R${multa:.2f}.')
print('Tenha um bom dia! Dirija com seguranca!')