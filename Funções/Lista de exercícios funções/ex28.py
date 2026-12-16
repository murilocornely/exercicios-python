def soma_dos_primeiros_num(num):
    if num == 0:
        return 0
    else:
        return num + soma_dos_primeiros_num(num - 1)
n = int(input('Informe um número qualquer: '))
print(f'A soma de todos os números anteriores de {n} é {soma_dos_primeiros_num(n)}.')
