horas = float(input("Digite a quantidade de horas de estudo planejadas: "))

if horas < 10:
    print("Quantidade muito baixa.")
elif horas > 40:
    print("Quantidade muito alta.")
else:
    print(f"Plano configurado com {horas:.0f} horas.")
    