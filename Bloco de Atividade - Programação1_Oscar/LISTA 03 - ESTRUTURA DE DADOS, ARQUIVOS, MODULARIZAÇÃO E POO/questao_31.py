"""
Questão 31 - Operações com conjuntos.

Dados os grupos A = {1, 2, 3, 4, 5} e B = {4, 5, 6, 7, 8}, exibe a união, a
interseção, as diferenças e a diferença simétrica.
Conceitos: set e operadores | (união), & (interseção), - (diferença) e
^ (diferença simétrica).
"""


def main():
    a = {1, 2, 3, 4, 5}
    b = {4, 5, 6, 7, 8}

    # sorted() exibe os elementos em ordem crescente (o set não tem ordem fixa)
    print(f"Elementos de A e B sem repetição: {sorted(a | b)}")
    print(f"Números presentes nos dois grupos: {sorted(a & b)}")
    print(f"Números apenas no Grupo A: {sorted(a - b)}")
    print(f"Números apenas no Grupo B: {sorted(b - a)}")
    print(f"Números que pertencem a apenas um dos grupos: {sorted(a ^ b)}")


if __name__ == "__main__":
    main()
