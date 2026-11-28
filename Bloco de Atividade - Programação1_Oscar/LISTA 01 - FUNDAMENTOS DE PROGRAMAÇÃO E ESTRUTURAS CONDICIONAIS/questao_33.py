"""
Questão 33 - Menor tempo de resposta.

Lê o tempo de resposta de 4 servidores e exibe o menor valor.
Conceitos: função min().
"""

t1 = float(input("Digite o tempo de resposta do servidor 1 (ms): "))
t2 = float(input("Digite o tempo de resposta do servidor 2 (ms): "))
t3 = float(input("Digite o tempo de resposta do servidor 3 (ms): "))
t4 = float(input("Digite o tempo de resposta do servidor 4 (ms): "))

if t1 < 0 or t2 < 0 or t3 < 0 or t4 < 0:
    print("Valores inválidos. O tempo não pode ser negativo.")
else:
    print(f"Menor tempo de resposta: {min(t1, t2, t3, t4)} ms")
