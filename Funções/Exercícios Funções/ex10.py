def obter_confimacao():
    while True:
        confirmacao = str(input('Deseja continuar? [S/N]: ')).upper().strip()
        if confirmacao == 'S':
            return 'S'
        elif confirmacao == 'N':
            return 'N'
x = obter_confimacao()
