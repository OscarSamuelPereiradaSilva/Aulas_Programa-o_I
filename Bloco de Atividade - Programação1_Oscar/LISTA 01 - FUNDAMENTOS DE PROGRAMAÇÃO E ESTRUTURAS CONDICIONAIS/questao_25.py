"""
Questão 25 - Plano de horas de estudo.

Lê as horas de estudo planejadas e verifica se a quantidade é adequada:
menos de 10 horas é muito baixa e mais de 40 horas é muito alta.
"""

horas = float(input("Digite a quantidade de horas de estudo planejadas: "))

if horas < 0:
    print("Valor inválido. As horas não podem ser negativas.")
elif horas < 10:
    print("Quantidade muito baixa.")
elif horas > 40:
    print("Quantidade muito alta.")
else:
    # Entre 10 e 40 horas (inclusive)
    print(f"Plano configurado com {horas:.0f} horas.")
