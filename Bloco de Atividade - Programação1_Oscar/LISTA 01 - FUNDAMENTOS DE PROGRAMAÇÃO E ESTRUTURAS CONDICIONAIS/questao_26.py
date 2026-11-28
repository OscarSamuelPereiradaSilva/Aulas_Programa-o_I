"""
Questão 26 - Faixa etária.

Lê a idade e classifica a pessoa como Criança (até 12 anos),
Adolescente (de 13 a 18 anos) ou Adulto (acima de 18 anos).
"""

idade = int(input("Digite a idade da pessoa: "))

if idade < 0:
    print("Idade inválida.")
elif idade <= 12:
    print("Criança")
elif idade <= 18:
    print("Adolescente")
else:
    print("Adulto")
