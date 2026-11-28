"""
Questão 16 - Resistência elétrica (1ª Lei de Ohm).

Lê a tensão (V) e a corrente (A) e calcula a resistência.
Fórmula: R = V / I
"""

V = float(input("Digite a tensão em volts (V): "))
I = float(input("Digite a corrente elétrica (A): "))

if I == 0:
    # Evita divisão por zero
    print("Valor inválido. A corrente deve ser diferente de zero.")
else:
    print(f"Resistência elétrica: {V / I:.2f} ohms")
