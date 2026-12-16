# Peça para o usuário digitar um número. Exiba se o número digitado está no intervalo entre 10 e 50 (inclusive) E se ele é um número par.

num = int(input("Informe um número: "))
if num >= 10 and num <= 50:
    intervalo = "está no intervalo entre 10 e 50"
else:
    intervalo = "não está no intervalo entre 10 e 50"
if num % 2 == 0:
    par_ou_impar = "é par"
else:
    par_ou_impar = "não é par"
print("O número", intervalo, "e ele", par_ou_impar)