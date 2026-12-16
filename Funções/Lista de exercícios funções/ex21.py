def tabuada():
    for numero in range(1, 11):
        print(f' --- Tabuada do {numero} ---')
        for multipicador in range(1,10):
            print(f'{numero} x {multipicador} = {numero*multipicador}')
tabuada()