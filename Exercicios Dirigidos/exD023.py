# O Índice Ultravioleta (UV) mede o nível de radiação solar na superfície da Terra. 
#Escreva um programa que receba o valor do índice UV atual (número real/float) 
#e exiba o nível de risco e a recomendação de proteção de acordo com a tabela da Organização Mundial da Saúde:

# - UV **menor que 3.0**: Risco Baixo (Uso de óculos de sol padrão).
# - UV **de 3.0 até 5.9**: Risco Moderado (Aplicar protetor solar FPS 15+).
# - UV **de 6.0 até 7.9**: Risco Alto (Evitar o sol ao meio-dia e usar chapéu).
# - UV **de 8.0 para cima**: Risco Muito Alto / Extremo (Permanecer em locais cobertos).
# O Índice Ultravioleta (UV) mede o nível de radiação solar na superfície da Terra. 
uv_atual = float(input("Informe o índice UV atual: "))
if uv_atual < 3:
    print("Risco Baixo (Uso de óculos de sol padrão).")
elif uv_atual >= 3 and uv_atual < 6:
    print("Risco Moderado (Aplicar protetor solar FPS 15+).")
elif uv_atual >= 6 and uv_atual < 8:
    print("Risco Alto (Evitar o sol ao meio-dia e usar chapéu).")
else:
    print("Risco Muito Alto / Extremo (Permanecer em locais cobertos).")
