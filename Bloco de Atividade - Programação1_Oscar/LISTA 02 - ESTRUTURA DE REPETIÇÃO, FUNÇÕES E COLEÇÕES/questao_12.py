"""
Questão 12 - Dicionário de quadrados.

Cria um dicionário em que a chave é um número de 1 a 10 e o valor é o
quadrado desse número.
Conceitos: dicionário, operador de potência (**) e laço for.
"""


def gerar_quadrados(inicio, fim):
    """Retorna um dicionário {numero: numero ao quadrado} de inicio a fim."""
    quadrados = {}
    for numero in range(inicio, fim + 1):
        quadrados[numero] = numero ** 2
    return quadrados


def main():
    quadrados = gerar_quadrados(1, 10)
    for chave, valor in quadrados.items():
        print(f"{chave}: {valor}")


if __name__ == "__main__":
    main()
