def analisar_nota(nota_do_aluno):
    if nota_do_aluno >= 7:
        print("Estudante \033[32mAprovado!\033[m")
    else:
        print("Estudante em \033[31mRecuperação!\033[m")
analisar_nota(8.2)
analisar_nota(3.5)
