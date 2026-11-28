"""
Questão 10 - Menor latência.

Lê a latência (em ms) de 10 testes e exibe a menor registrada.
Conceitos: laço for e busca do menor valor com uma variável auxiliar.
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


def encontrar_menor(quantidade):
    """Lê 'quantidade' latências e retorna a menor delas."""
    menor = None  # ainda não há nenhum valor registrado

    for i in range(quantidade):
        latencia = ler_decimal(f"Digite a latência do teste {i + 1} (ms): ", minimo=0)
        # No primeiro teste, ou quando aparece um valor menor, atualiza o menor
        if menor is None or latencia < menor:
            menor = latencia

    return menor


def main():
    menor = encontrar_menor(10)
    print(f"Menor latência registrada: {menor} ms")


if __name__ == "__main__":
    main()
