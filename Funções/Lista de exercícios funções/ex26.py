def fatorial(num):
    if num == 0 or num == 1:
        return 1
    else:
        return num * fatorial(num - 1)
valor_do_usuario = int(input('Informe um número para descobrir seu fatorial: '))
fat = fatorial(valor_do_usuario)
print(f'O fatorial de {valor_do_usuario} é {fat}')
