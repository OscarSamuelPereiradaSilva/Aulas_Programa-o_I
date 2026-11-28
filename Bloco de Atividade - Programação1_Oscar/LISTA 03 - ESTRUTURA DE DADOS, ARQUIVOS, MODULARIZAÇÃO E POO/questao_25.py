"""
Questão 25 - Valores repetidos em uma matriz 4x3.

Lê os valores de uma matriz com 4 linhas e 3 colunas e informa se existe
algum valor repetido.
Conceitos: matriz (lista de listas), laços aninhados e conjunto (set).
Melhoria: em vez de quatro laços aninhados comparando todos os pares, os
valores são colocados em uma lista única; se o conjunto (que remove repetidos)
tiver menos elementos que a lista, existe repetição.
"""

LINHAS = 4
COLUNAS = 3


def ler_decimal(mensagem, minimo=None, maximo=None):
    """Lê um número decimal, repetindo até a entrada ser válida."""
    while True:
        try:
            valor = float(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número.")
            continue
        if minimo is not None and valor < minimo:
            print(f"O valor deve ser maior ou igual a {minimo}.")
        elif maximo is not None and valor > maximo:
            print(f"O valor deve ser menor ou igual a {maximo}.")
        else:
            return valor


def ler_matriz(linhas, colunas):
    """Lê os valores e retorna a matriz como lista de listas."""
    matriz = []
    for i in range(linhas):
        linha = []
        for j in range(colunas):
            linha.append(ler_decimal(f"Digite o valor da posição [{i}][{j}]: "))
        matriz.append(linha)
    return matriz


def tem_repetidos(matriz):
    """Retorna True se algum valor aparece mais de uma vez na matriz."""
    valores = []
    for linha in matriz:
        for valor in linha:
            valores.append(valor)
    return len(set(valores)) != len(valores)


def main():
    matriz = ler_matriz(LINHAS, COLUNAS)

    print("Matriz informada:")
    for linha in matriz:
        print(linha)

    if tem_repetidos(matriz):
        print("Existem valores repetidos na matriz.")
    else:
        print("Não existem valores repetidos na matriz.")


if __name__ == "__main__":
    main()
