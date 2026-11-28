"""
Questão 9 - Classificação de triângulos.

Lê três lados, verifica se formam um triângulo e o classifica em equilátero,
isósceles ou escaleno.
Conceitos: condição de existência de um triângulo, operadores lógicos
(and, or) e if/elif/else.
"""

l1 = float(input("Digite o valor do lado L1: "))
l2 = float(input("Digite o valor do lado L2: "))
l3 = float(input("Digite o valor do lado L3: "))

if l1 <= 0 or l2 <= 0 or l3 <= 0:
    print("Valores inválidos. Os lados devem ser maiores que zero.")
# Condição de existência: cada lado deve ser menor que a soma dos outros dois
elif l1 < l2 + l3 and l2 < l1 + l3 and l3 < l1 + l2:
    print("Os lados formam um triângulo.")

    if l1 == l2 == l3:
        print("O triângulo é equilátero.")      # três lados iguais
    elif l1 == l2 or l1 == l3 or l2 == l3:
        print("O triângulo é isósceles.")       # exatamente dois lados iguais
    else:
        print("O triângulo é escaleno.")        # três lados diferentes
else:
    print("Os valores não formam um triângulo.")
