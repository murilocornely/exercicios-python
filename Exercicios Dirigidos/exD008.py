# Crie um programa que defina uma variável lógica (True ou False) baseada na resposta do usuário se ele aceita os termos de uso. Exiba o tipo de dado dessa variável utilizando o comando type().

usuario = input("Você aceita os termos de uso? (sim/não): ").lower().strip()
aceitou = (usuario == "sim")
print("Status do aceite:", aceitou)
print("Tipo da variável 'aceitou':", type(aceitou))