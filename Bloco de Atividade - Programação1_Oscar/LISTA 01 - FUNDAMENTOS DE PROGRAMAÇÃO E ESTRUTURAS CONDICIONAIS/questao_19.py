"""
Questão 19 - Corrente elétrica a partir da potência.

Lê a potência (W) e a tensão (V) e calcula a corrente exigida.
Fórmula: I = P / V
"""

P = float(input("Digite a potência elétrica (W): "))
V = float(input("Digite a tensão de funcionamento (V): "))

if V == 0:
    # Evita divisão por zero
    print("Valor inválido. A tensão deve ser diferente de zero.")
else:
    print(f"Corrente elétrica exigida: {P / V:.2f} amperes")
