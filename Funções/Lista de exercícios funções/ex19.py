def fatorial(num):
    fat = 1
    for i in range(1, num+1):
        fat *= i 
    print(f'O fatorial de {num} é {fat}')
valor_do_usuario = int(input('Informe um número para descobrir seu fatorial: '))
fatorial(valor_do_usuario)
