"""
Questão 11 - Maior valor observado.

Lê o valor de 15 períodos e exibe o maior valor observado.
Conceitos: laço for e busca do maior valor com uma variável auxiliar.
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


def encontrar_maior(quantidade):
    """Lê 'quantidade' valores e retorna o maior deles."""
    maior = None  # ainda não há nenhum valor registrado

    for i in range(quantidade):
        valor = ler_decimal(f"Digite o valor do período {i + 1}: ")
        # No primeiro período, ou quando aparece um valor maior, atualiza o maior
        if maior is None or valor > maior:
            maior = valor

    return maior


def main():
    maior = encontrar_maior(15)
    print(f"Maior valor observado: {maior}")


if __name__ == "__main__":
    main()
