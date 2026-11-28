"""
Questão 6 - Expressão com raiz quadrada e raiz cúbica.

Calcula o valor de (8 * raiz(121) + 1)³ e depois a raiz cúbica desse valor.
Conceitos: módulo math, math.sqrt(), potenciação e raiz por expoente (1/3).
"""

import math

# raiz(121) = 11; 8 * 11 + 1 = 89; 89³ = 704969
valor = (8 * math.sqrt(121) + 1) ** 3
print(f"Valor da expressão: {valor}")

# A raiz cúbica equivale a elevar o número a 1/3
print(f"Raiz cúbica do valor obtido: {valor ** (1 / 3):.2f}")
