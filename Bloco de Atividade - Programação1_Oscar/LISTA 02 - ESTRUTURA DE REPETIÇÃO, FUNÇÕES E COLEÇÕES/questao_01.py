"""
Questaao 1 - Soma de numeros divisiveis por 6.

Le 10 numeros divisiveis por 6 (rejeitando os demais) e exibe a soma deles.
Conceitos: laço while, operador módulo (%), acumulador e contador.
"""


def ler_inteiro(mensagem):
    """Le um numero inteiro do usuario, repetindo ate a entrada ser valida."""
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")


def somar_divisiveis_por_6(quantidade):
    """Lê 'quantidade' números divisíveis por 6 e retorna a soma deles."""
    contador = 0  # quantos números válidos já foram lidos
    soma = 0      # acumulador da soma

    while contador < quantidade:
        numero = ler_inteiro("Digite um número divisível por 6: ")
        if numero % 6 == 0:  # resto zero indica divisibilidade
            soma += numero
            contador += 1
        else:
            print("Número inválido. Deve ser divisível por 6.")

    return soma


def main():
    soma = somar_divisiveis_por_6(10)
    print(f"Soma dos valores: {soma}")


if __name__ == "__main__":
    main()
