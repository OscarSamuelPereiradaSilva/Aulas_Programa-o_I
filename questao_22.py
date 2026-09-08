nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2
situacao = "Aprovado" if media >= 6.0 else "Reprovado"

print(f"Media final: {media:.2f}")
print(f"Situação academica: {situacao}")
