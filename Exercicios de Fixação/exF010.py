#Desenvolva um algoritmo que receba uma quantidade de dias informada pelo usuário
#e calcule quantos dias equivalem em horas e em minutos.
dias = int(input("Diga uma quantidade de dias aleatório: "))
horas = dias * 24
minutos = horas * 60
print(f"{dias} dias em horas é {horas}h. E em minutos é {minutos}m")