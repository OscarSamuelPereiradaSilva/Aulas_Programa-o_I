nota = float(input("Digite a nota final do estudante: "))

if nota < 0 or nota > 10:
    print("Nota inválida.")
elif nota >= 7.0:
    print("Aprovado")
elif nota >= 5.0:
    print("Recuperação")
else:
    print("Reprovado")
    