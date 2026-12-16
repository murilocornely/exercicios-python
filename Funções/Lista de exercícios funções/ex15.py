def ano_bissexto(ano):
    if ano % 4 == 0 and ano % 100 != 0 or  ano % 400 == 0:
        return 'é bissexto'
    else:
        return 'não é bissexto'
ano_atual = int(input('Informe o ano atual: '))
print(f'O ano atual {ano_bissexto(ano_atual)}.')
