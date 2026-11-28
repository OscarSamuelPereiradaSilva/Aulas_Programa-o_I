"""
Questão 34 - Equação do 2º grau (Bhaskara).

Lê os coeficientes a, b e c de ax² + bx + c = 0 e calcula as raízes reais.
Fórmulas: delta = b² - 4ac  e  x = (-b ± raiz(delta)) / (2a)
"""

import math

a = float(input("Digite o coeficiente a: "))
b = float(input("Digite o coeficiente b: "))
c = float(input("Digite o coeficiente c: "))

if a == 0:
    # Se a = 0 a equação deixa de ser do 2º grau (e a fórmula dividiria por zero)
    print("Valor inválido. O coeficiente a deve ser diferente de zero.")
else:
    delta = b ** 2 - 4 * a * c

    if delta < 0:
        print("Não há raízes reais.")
    elif delta == 0:
        # "+ 0.0" evita que apareça "-0.00" quando o resultado é zero
        raiz = -b / (2 * a) + 0.0
        print(f"Raiz única: {raiz:.2f}")
    else:
        raiz_delta = math.sqrt(delta)
        x1 = (-b + raiz_delta) / (2 * a) + 0.0
        x2 = (-b - raiz_delta) / (2 * a) + 0.0
        print(f"Raízes reais: {x1:.2f} e {x2:.2f}")
