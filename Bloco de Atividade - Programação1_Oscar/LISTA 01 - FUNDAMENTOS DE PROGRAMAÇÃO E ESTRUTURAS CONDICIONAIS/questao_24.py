"""
Questão 24 - Média de medições válidas.

Lê a medição de 5 sensores, considera válidas apenas as medições maiores que 0
e menores que 1000, e calcula a média delas.
Conceitos: list comprehension (cria a lista filtrando os valores) e sum()/len().
"""

s1 = float(input("Digite a medição do sensor 1: "))
s2 = float(input("Digite a medição do sensor 2: "))
s3 = float(input("Digite a medição do sensor 3: "))
s4 = float(input("Digite a medição do sensor 4: "))
s5 = float(input("Digite a medição do sensor 5: "))

# Mantém somente as medições dentro do intervalo válido (0 < medição < 1000)
validas = [m for m in (s1, s2, s3, s4, s5) if 0 < m < 1000]

# Uma lista vazia é considerada falsa; assim evitamos dividir por zero
if validas:
    print(f"Média das medições válidas: {sum(validas) / len(validas):.2f}")
else:
    print("Nenhuma medição válida foi registrada.")
