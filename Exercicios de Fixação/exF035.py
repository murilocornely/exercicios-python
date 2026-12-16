# **Contexto:** Uma estufa automatizada monitora a temperatura de seus canteiros para garantir a saúde das plantas. 
#O sistema faz a checagem em **2 canteiros** diferentes. 
#Em cada canteiro, o sensor realiza **3 medições** de temperatura seguidas para calcular uma média ou analisar a oscilação.

# **O Desafio:** Desenvolva um algoritmo que utilize laços encadeados para simular essa checagem. 
#O programa deve passar de canteiro em canteiro (laço externo). 
#Para cada canteiro, o programa deve solicitar que o operador digite as 3 temperaturas coletadas pelos sensores (laço interno).

# A cada temperatura digitada, o programa deve avaliar o estado do canteiro naquele exato momento usando `elif` e exibir 
#um alerta visual no terminal:

# - Temperatura **abaixo de 15°C**: Exiba `"⚠️ ALERTA: Ativar Aquecedores!"`
# - Temperatura **entre 15°C e 28°C**: Exiba `"✅ Temperatura Ideal."`
# - Temperatura **acima de 28°C e até 35°C**: Exiba `"⚠️ ALERTA: Ativar Resfriamento!"`
# - Temperatura **acima de 35°C**: Exiba `"🚨 ATENÇÃO CRÍTICA: Risco de perda de manejo!"`
reset = "\033[m"
azul = "\033[34m"
vermelho = "\033[31m"
verde = "\033[32m"
for canteiros in range(1,3):
    print(f"{f' Canteiro {canteiros} ':=^30}")
    for medições in range(1,4):
        temperatura = float(input(f"Informe a {medições}ª temperatura(°C): "))
        if temperatura < 15:
            print(f"⚠️ {vermelho} ALERTA: Ativar Aquecedores!{reset}")
        elif temperatura >= 15 and temperatura <= 28:
            print(f"✅ {verde} Temperatura Ideal.{reset}")
        elif temperatura > 28 and temperatura <= 35:
            print(f"⚠️ {azul} ALERTA: Ativar Resfriamento!{reset}")
        else:
            print(f"🚨 {vermelho} ATENÇÃO CRÍTICA: Risco de perda de manejo!{reset}")
print("=-"*25)