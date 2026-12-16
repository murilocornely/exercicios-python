def par_ou_impar(num):
    if num % 2 == 0:
        return 'par'
    else:
        return 'ímpar'
numero = int(input('Informe um número: '))
print(f'O número {numero} é {par_ou_impar(numero)}.')
