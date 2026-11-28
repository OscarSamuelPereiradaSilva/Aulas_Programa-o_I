"""
Questão 18 - Potência elétrica.

Lê a tensão (V) e a corrente (A) e calcula a potência do equipamento.
Fórmula: P = V x I
"""

V = float(input("Digite a tensão de funcionamento (V): "))
I = float(input("Digite a corrente elétrica consumida (A): "))

print(f"Potência do equipamento: {V * I:.2f} watts")
