"""
Questão 12 - Total de produtos recebidos.

Lê a quantidade de produtos recebidos em 4 setores e exibe o total.
Conceitos: entrada de dados, soma e validação simples.
"""

setor1 = int(input("Digite a quantidade de produtos do setor 1: "))
setor2 = int(input("Digite a quantidade de produtos do setor 2: "))
setor3 = int(input("Digite a quantidade de produtos do setor 3: "))
setor4 = int(input("Digite a quantidade de produtos do setor 4: "))

if setor1 < 0 or setor2 < 0 or setor3 < 0 or setor4 < 0:
    print("Valores inválidos. A quantidade não pode ser negativa.")
else:
    print(f"Total de produtos recebidos: {setor1 + setor2 + setor3 + setor4}")
