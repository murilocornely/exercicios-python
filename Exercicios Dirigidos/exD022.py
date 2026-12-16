# Em um jogo online de cartas competitivas, os jogadores acumulam pontos de experiência (XP) ao vencer partidas. 
#Desenvolva um script que peça a quantidade atual de XP do jogador e informe em qual liga/patamar ele se encontra:

# - XP **menor que 1.000**: Liga "Bronze"
# - XP **de 1.000 a 2.999**: Liga "Prata"
# - XP **de 3.000 a 4.999**: Liga "Ouro"
# - XP **de 5.000 a 7.999**: Liga "Platina"
# - XP **de 8.000 para cima**: Liga "Diamante "
cor_reset = "\033[m"
xp = float(input("Qual o seu nível de XP? "))
if xp < 1000:
    liga = f"\033[30mBronze{cor_reset}"
elif xp >= 1000 and xp < 3000:
    liga = f"\033[37mPrata{cor_reset}"
elif xp >= 3000 and xp < 5000:
    liga = f"\033[33mOuro{cor_reset}"
elif xp >= 5000 and xp < 8000:
    liga = f"\033[36mPlatina{cor_reset}"
else:
    liga = f"\033[34mDiamante{cor_reset}"
print(f"Com {xp}XP você está na liga {liga}")
