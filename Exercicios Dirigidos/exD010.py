# Crie um algoritmo que receba uma quantidade de dias informada pelo usuário e converta esse valor para o equivalente em horas, minutos e segundos.

dias = int(input("Dias: "))
horas = dias * 24
minutos = horas * 60
segundos = minutos * 60

print("---", dias, "dias em: ---")
print("Horas:", horas)
print("Minutos:", minutos)
print("Segundos:", segundos)