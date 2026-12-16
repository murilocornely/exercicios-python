def converter_km_para_ms(velocidade_km):
    return velocidade_km / 3.6
velocidade_do_carro = float(input('Informe a velocidade do carro em km/h: '))
print(f'{velocidade_do_carro}km/h em m/s é: \033[032m{converter_km_para_ms(velocidade_do_carro):.2f}m/s\033[m')
