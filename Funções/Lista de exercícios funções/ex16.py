def convertor(dado):
    try:
        dado = int(dado)
    except (ValueError, TypeError):
        return 1
    if dado < 0:
        return 1
    return dado
dado_aleatorio = str(input('Diga qualquer coisa: '))
dado_convertido = convertor(dado_aleatorio)
print(dado_convertido)
print(f'Tipo da variável: {type(dado_convertido)}')
