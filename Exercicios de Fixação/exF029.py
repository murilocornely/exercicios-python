#Desenvolva um sistema de votação para 3 eleitores. O programa deve rodar um laço que repete 3 vezes (uma para cada eleitor). 
#A cada rodada, o usuário digita seu voto (1 para o Candidato A ou 2 para o Candidato B). 
#No final, o programa deve exibir o total de votos que cada candidato recebeu.
candidato_a = 0 
candidato_b = 0
for i in range(1,4):
    print("=-"*10)
    print("[1] Candidato A\n[2] Candidato B")
    voto = 0
    while voto != 1 and voto != 2:
        voto = int(input("Informe seu voto: "))
    if voto == 1:
        candidato_a += 1
    else:
        candidato_b += 1
if candidato_a > candidato_b:
    vencedor = "candidato a"
else:
    vencedor = "candidato B"
print(f"Candidato A = {candidato_a} votos\nCandidato B = {candidato_b} votos")
print(f"O vencedor é o {vencedor}")
