def primo(num):
    soma = 0
    for i in range(1, num + 1):
        if num % i == 0:
            soma += 1
    if soma == 2:
        return num
    else:
        return
lista_de_numeros = []
quantidade_de_numeros = 0
while True:
    numero = int(input('Informe um número: '))
    quantidade_de_numeros += 1
    lista_de_numeros.append(numero)
    quer_continuar = str(input('Quer informar mais um número? [S/N]: ')).upper().strip()
    if quer_continuar == 'N':
        break
lista_dos_numeros_primos = []
for indice in range(0, quantidade_de_numeros):
    retorno = primo(lista_de_numeros[indice])
    if retorno != None:
        lista_dos_numeros_primos.append(retorno)
print(f'Os números primos dessa lista são os: {lista_dos_numeros_primos}')
