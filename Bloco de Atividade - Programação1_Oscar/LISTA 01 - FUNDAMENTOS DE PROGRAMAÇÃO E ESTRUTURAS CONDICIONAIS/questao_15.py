"""
Questão 15 - Média ponderada.

Lê duas notas e calcula a média final com pesos 4 (primeira avaliação) e
6 (segunda avaliação).
Fórmula: média = (nota1 x 4 + nota2 x 6) / 10
"""

nota1 = float(input("Digite a nota da primeira avaliação: "))
nota2 = float(input("Digite a nota da segunda avaliação: "))

if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10:
    print("Notas inválidas. Digite valores entre 0 e 10.")
else:
    # A soma dos pesos (4 + 6) é 10
    media = (nota1 * 4 + nota2 * 6) / 10
    print(f"Média final do estudante: {media:.2f}")
