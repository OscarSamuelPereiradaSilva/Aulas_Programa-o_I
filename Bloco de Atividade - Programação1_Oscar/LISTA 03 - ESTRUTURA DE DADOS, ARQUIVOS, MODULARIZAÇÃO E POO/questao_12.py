"""
Questão 12 - Soma de números divisíveis por 3.

Lê 10 números divisíveis por 3 (rejeitando os demais) e exibe a soma deles.
Conceitos: laço while, operador módulo (%), acumulador e contador.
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


def somar_divisiveis_por_3(quantidade):
    """Lê 'quantidade' números divisíveis por 3 e retorna a soma."""
    contador = 0  # quantos números válidos já foram lidos
    soma = 0      # acumulador

    while contador < quantidade:
        numero = ler_inteiro("Digite um número divisível por 3: ")
        if numero % 3 == 0:  # resto zero indica divisibilidade
            soma += numero
            contador += 1
        else:
            print("Número inválido. Deve ser divisível por 3.")

    return soma


def main():
    print(f"Soma dos valores: {somar_divisiveis_por_3(10)}")


if __name__ == "__main__":
    main()
