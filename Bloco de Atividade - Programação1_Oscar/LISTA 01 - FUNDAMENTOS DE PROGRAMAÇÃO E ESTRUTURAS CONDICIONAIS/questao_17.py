"""
Questão 17 - Corrente elétrica (1ª Lei de Ohm).

Lê a tensão (V) e a resistência (ohms) e calcula a corrente.
Fórmula: I = V / R
"""

V = float(input("Digite a tensão fornecida (V): "))
R = float(input("Digite a resistência do circuito (ohms): "))

if R == 0:
    # Evita divisão por zero
    print("Valor inválido. A resistência deve ser diferente de zero.")
else:
    print(f"Corrente elétrica resultante: {V / R:.2f} amperes")
