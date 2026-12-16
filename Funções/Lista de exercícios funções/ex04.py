def conversor_para_minutos(hora):
    return hora * 60
tempo = int(input('Diga um número em horas: '))
print(f'{tempo}H em min é {conversor_para_minutos(tempo)}min')
