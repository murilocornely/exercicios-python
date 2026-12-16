# Escreva um algoritmo que leia o status de uma variável sistema_bloqueado (booleano). Utilizando o operador not, verifique se o sistema está liberado para uso e exiba a mensagem correspondente.

status = str(input("O sistema está bloqueado? [S/N]: ")).lower().strip()
sistema_bloqueado = True
if status == "s":
    sistema_bloqueado = False
if not sistema_bloqueado:
    print("Acesso suspenso. Sistema bloqueado.")
else:
    print("O sistema está liberado para uso.")
