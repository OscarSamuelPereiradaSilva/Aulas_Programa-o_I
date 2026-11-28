"""
Questão 19 - Utilização da CPU em ordem inversa.

Lê 7 valores de utilização da CPU (em %) e os exibe do último para o primeiro.
Conceitos: lista e laço for com range() decrescente.
"""


def ler_inteiro(mensagem, minimo=None, maximo=None):
    """Lê um número inteiro, repetindo até a entrada ser válida."""
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")
            continue
        if minimo is not None and valor < minimo:
            print(f"O valor deve ser maior ou igual a {minimo}.")
        elif maximo is not None and valor > maximo:
            print(f"O valor deve ser menor ou igual a {maximo}.")
        else:
            return valor


def ler_valores(quantidade):
    """Lê 'quantidade' valores de utilização (0 a 100) e retorna a lista."""
    valores = []
    for i in range(quantidade):
        valores.append(ler_inteiro(f"Digite o valor {i + 1} de utilização da CPU (%): ", minimo=0, maximo=100))
    return valores


def exibir_invertido(valores):
    """Imprime os valores do último índice até o primeiro."""
    for i in range(len(valores) - 1, -1, -1):
        print(valores[i])


def main():
    valores = ler_valores(7)
    exibir_invertido(valores)


if __name__ == "__main__":
    main()
