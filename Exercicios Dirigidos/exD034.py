# Uma fábrica de sucos inspeciona o controle de acidez (pH) de **2 lotes** de frutas por dia. 
# De cada lote, são retiradas **3 amostras** para análise laboratorial. 
# O sistema de controle de qualidade deve ler o pH de cada amostra 
# e indicar o destino imediato daquele segmento do lote baseado nas faixas de pH:

# - pH **abaixo de 4.0**: "Amostra Muito Ácida: Encaminhar para Ajuste químico"
# - pH **entre 4.0 e 4.5**: "Amostra Ideal: Liberado para Prensagem direta"
# - pH **acima de 4.5**: "Amostra Alcalina/Passada: Descartar componente do lote!"
for lotes in range(1,3):
    print(f"{f' {lotes}° Lote':-^25}")
    for amostras in range(1,4):
        ph = float(input(f"Informe o pH da {amostras}ª amostra: "))
        if ph < 4:
            print("Amostra Muito Ácida: Encaminhar para Ajuste químico")
        elif ph <= 4.5:
            print("Amostra Ideal: Liberado para Prensagem direta")
        else:
            print("Amostra Alcalina/Passada: Descartar componente do lote!")
