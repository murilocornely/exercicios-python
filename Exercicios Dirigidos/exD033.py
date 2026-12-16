# Em um jogo de tabuleiro digital composto por quadrantes, o jogador faz jogadas em **2 rodadas**.
# Em cada rodada, ele lança **3 dardos** em direção ao tabuleiro. Cada dardo atinge uma distância do centro medida em centímetros.
# Crie um algoritmo que processe a distância de cada dardo lançado e calcule a pontuação usando a seguinte regra:

# - Distância **menor ou igual a 5cm**: Ganha 100 pontos ("Centro Perfeito!")
# - Distância **entre 5.1cm e 15cm**: Ganha 50 pontos ("Área Intermediária")
# - Distância **maior que 15cm**: Ganha 10 pontos ("Borda externa")
pontos = 0
for rodadas in range(1,3):
    print(f"{f' {rodadas}ª Rodada ':-^25}")
    for dardos in range(1,4):
        distancia = float(input(f"Qual a distância(cm) do {dardos}° dardo? "))
        if distancia < 0:
            print("Opção Inválida")
        elif distancia <= 5:
            print("Centro Perfeito!")
            pontos += 100
        elif distancia <= 15:
            print("Área Intermediária")
            pontos += 50
        else:
            print("Borda externa")
            pontos += 10
print(f"A quantidade total de pontos das duas rodadas é de: {pontos}")
