"""
Questão 30 - Situação final do estudante.

Lê a nota final e classifica: Aprovado (>= 7,0), Recuperação (>= 5,0 e < 7,0)
ou Reprovado (< 5,0). Notas fora do intervalo de 0 a 10 são inválidas.
"""

nota = float(input("Digite a nota final do estudante: "))

if nota < 0 or nota > 10:
    print("Nota inválida.")
elif nota >= 7.0:
    print("Aprovado")
elif nota >= 5.0:
    print("Recuperação")
else:
    print("Reprovado")
