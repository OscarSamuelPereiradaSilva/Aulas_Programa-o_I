"""
Questão 20 - Soma de medições de memória.

Lê 5 medições de memória e exibe a soma de todas elas.
Conceitos: lista, laço for e acumulador.
"""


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


def ler_medicoes(quantidade):
    """Lê 'quantidade' medições (>= 0) e retorna a lista."""
    medicoes = []
    for i in range(quantidade):
        medicoes.append(ler_decimal(f"Digite a medição {i + 1} de memória: ", minimo=0))
    return medicoes


def main():
    medicoes = ler_medicoes(5)

    soma = 0
    for medicao in medicoes:
        soma += medicao

    print(f"Soma de todos os valores registrados: {soma}")


if __name__ == "__main__":
    main()
