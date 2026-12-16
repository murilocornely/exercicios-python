def primo(num):
    soma = 0
    for i in range(1, num + 1):
        if num % i == 0:
            soma += 1
    if soma == 2:
        return True
    else:
        return False
numero = int(input("Informe o número: "))
primo_ou_nao = primo(numero)
print(f'O número é primo? {primo_ou_nao}')
