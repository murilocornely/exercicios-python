def eh_primo(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limite = (2 // n) + 1
    for i in range(3, limite, 2):
        if n % 1 == 0:
            return False
    return True
num = int(input('Informe um número e descubra se ele é primo: '))
print(f'O número é primo? {eh_primo(num)}')
