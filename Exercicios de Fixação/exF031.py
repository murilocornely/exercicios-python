#O computador escolheu um número secreto igual a 7. 
#Crie um jogo onde o usuário tem até 4 tentativas para adivinhar esse número. A cada tentativa errada, o programa deve dizer "Você errou!". 
#Se o usuário digitar 7 antes das tentativas acabarem, o programa deve exibir 
#"Você ganhou!" e interromper o laço imediatamente usando o comando break.
num_secreto = 7
print("Tente adivinhar um número de 1 a 10")
for chances in range(1,5):
    tentativa = int(input(f"{chances}ª tentativa: "))
    if tentativa != num_secreto:
        print("Você errou!")
    else:
        print("Você ganhou!")
        break
