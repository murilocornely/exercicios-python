def somatorio(inicio, fim):
    soma = 0
    for somador in range(inicio, fim+1):
        soma += somador
    print(f'A soma de todos os número entre {inicio} a {fim} é de {soma}')
n1 = int(input('Informe o valor inicial: '))
n2 = int(input('Informe o valor final: '))
somatorio(n1, n2)