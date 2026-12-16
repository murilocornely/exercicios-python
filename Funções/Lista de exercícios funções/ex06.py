def convertor_para_f(celsius):
    return (celsius * 1.8) + 32
temperatura_c = float(input('Informe a temperatura em ºC: '))
print(f'Em ºF fica {convertor_para_f(temperatura_c):.2f}ºF')