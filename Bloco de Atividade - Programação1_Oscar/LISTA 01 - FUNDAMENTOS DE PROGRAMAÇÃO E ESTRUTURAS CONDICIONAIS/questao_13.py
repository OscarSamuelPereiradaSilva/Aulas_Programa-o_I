"""
Questão 13 - Temperatura média de sensores.

Lê a temperatura de 3 sensores e calcula a média.
Conceitos: média aritmética e formatação com casas decimais.
"""

sensor1 = float(input("Digite a temperatura do sensor 1 (°C): "))
sensor2 = float(input("Digite a temperatura do sensor 2 (°C): "))
sensor3 = float(input("Digite a temperatura do sensor 3 (°C): "))

# Média = soma dos valores dividida pela quantidade de valores
media = (sensor1 + sensor2 + sensor3) / 3

print(f"Temperatura média registrada: {media:.2f} °C")
