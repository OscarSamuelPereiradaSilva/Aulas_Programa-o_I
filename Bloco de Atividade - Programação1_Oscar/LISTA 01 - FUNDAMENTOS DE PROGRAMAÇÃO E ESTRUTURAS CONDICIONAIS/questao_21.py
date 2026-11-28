"""
Questão 21 - Magnitude de uma variação de temperatura.

Lê uma variação de temperatura (positiva ou negativa) e exibe sua magnitude,
ou seja, o valor sem o sinal (valor absoluto).
Conceitos: módulo math e math.fabs().
"""

import math

variacao = float(input("Digite a variação registrada (°C): "))

# math.fabs() retorna o valor absoluto (sem sinal) como número decimal
print(f"Magnitude da diferença: {math.fabs(variacao)} °C")
