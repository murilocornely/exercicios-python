# Em um balcão de check-in, a mala despachada pelo passageiro passa por uma balança rígida. 
# O limite máximo permitido sem custos para voos domésticos é de **23 kg**. 
# Desenvolva um programa que leia o peso da mala e aplique as seguintes condicionais:

# - Peso **até 5 kg**: Mala muito leve. Liberada sem taxas.
# - Peso **maior que 5 kg e até 23 kg**: Peso padrão de viagem. Liberada sem taxas.
# - Peso **maior que 23 kg e até 32 kg**: Peso acima do permitido. Exibir: `"Cobrar Taxa de Excesso de Bagagem"`.
# - Peso **acima de 32 kg**: Peso perigoso para operadores de pátio. Exibir: `"Despacho Recusado! Distribua o peso em duas malas"`.
peso_da_mala = float(input("Informe o peso da mala(Kg): "))
if peso_da_mala <= 5:
    print("Mala muito leve. Liberada sem taxas.")
elif peso_da_mala > 5 and peso_da_mala <= 23:
    print("Peso padrão de viagem. Liberada sem taxas.")
elif peso_da_mala > 23 and peso_da_mala <= 32:
    print("Peso acima do permitido. Cobrar Taxa de Excesso de Bagagem")
else:
    print("Peso perigoso para operadores de pátio. Despacho Recusado! Distribua o peso em duas malas")
