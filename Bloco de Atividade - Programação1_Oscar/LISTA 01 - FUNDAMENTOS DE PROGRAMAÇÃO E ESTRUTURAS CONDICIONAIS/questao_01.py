"""
Questão 1 - Conversão de tempo para segundos.

Lê uma quantidade de horas e de minutos e exibe o tempo total em segundos.
Conceitos: entrada de dados, conversão de unidades e f-string.
"""

# float aceita valores decimais (ex.: 1.5 hora)
horas = float(input("Digite a quantidade de horas: "))
minutos = float(input("Digite a quantidade de minutos: "))

if horas < 0 or minutos < 0:
    print("Valores inválidos. Digite valores maiores ou iguais a zero.")
else:
    # 1 hora = 3600 segundos e 1 minuto = 60 segundos
    segundos = horas * 3600 + minutos * 60
    print(f"Tempo total decorrido: {segundos:.0f} segundos")
