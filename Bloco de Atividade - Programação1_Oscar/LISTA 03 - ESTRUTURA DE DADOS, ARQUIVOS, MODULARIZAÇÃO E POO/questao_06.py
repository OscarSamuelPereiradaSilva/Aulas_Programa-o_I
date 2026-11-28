"""
Questão 6 - Números entre dois valores.

Lê dois valores inteiros e exibe todos os números do menor ao maior,
inclusive, independentemente da ordem em que foram digitados.
Conceitos: min(), max() e laço for com range().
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


def exibir_intervalo(valor1, valor2):
    """Imprime os números do menor ao maior valor (ambos inclusos)."""
    inicio = min(valor1, valor2)
    fim = max(valor1, valor2)

    # O range não inclui o último valor, por isso somamos 1 ao fim
    for numero in range(inicio, fim + 1):
        print(numero)


def main():
    valor1 = ler_inteiro("Digite o primeiro valor: ")
    valor2 = ler_inteiro("Digite o segundo valor: ")
    exibir_intervalo(valor1, valor2)


if __name__ == "__main__":
    main()
