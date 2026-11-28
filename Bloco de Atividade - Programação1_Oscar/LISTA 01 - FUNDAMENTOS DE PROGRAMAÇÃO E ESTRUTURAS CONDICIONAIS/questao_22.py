"""
Questão 22 - Média e situação acadêmica.

Lê duas notas, calcula a média e informa se o estudante está aprovado
(média maior ou igual a 6,0) ou reprovado.
"""

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10:
    print("Notas inválidas. Digite valores entre 0 e 10.")
else:
    media = (nota1 + nota2) / 2
    situacao = "Aprovado" if media >= 6.0 else "Reprovado"

    print(f"Média final: {media:.2f}")
    print(f"Situação acadêmica: {situacao}")
