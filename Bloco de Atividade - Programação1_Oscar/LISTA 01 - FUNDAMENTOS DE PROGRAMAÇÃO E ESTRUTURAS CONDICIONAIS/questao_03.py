"""
Questão 3 - Potenciação.

Lê a base (n) e o expoente (x) e calcula n elevado a x.
Conceitos: operador de potência (**) e validação de casos especiais.
"""

n = float(input("Digite o valor de n (base): "))
x = float(input("Digite o valor de x (expoente): "))

if n == 0 and x < 0:
    # Zero elevado a expoente negativo seria uma divisão por zero
    print("Operação inválida: zero não pode ser elevado a expoente negativo.")
elif n < 0 and x != int(x):
    # Base negativa com expoente decimal não tem resultado real
    print("Operação inválida: base negativa com expoente decimal.")
else:
    print(f"O valor de n^x é: {n ** x}")
