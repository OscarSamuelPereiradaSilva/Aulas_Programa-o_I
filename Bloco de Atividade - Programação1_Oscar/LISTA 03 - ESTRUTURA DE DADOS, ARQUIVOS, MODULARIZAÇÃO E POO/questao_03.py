"""
Questão 3 - Análise de latências.

Lê a latência (em ms) de 10 testes. Uma latência de até 100 ms é considerada
adequada; acima disso, há lentidão. Exibe a quantidade de testes adequados e
com lentidão, a média e a maior latência.
Conceitos: laço for, lista, contadores, sum() e max().
"""

LIMITE_ADEQUADO = 100  # em milissegundos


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


def ler_latencias(quantidade):
    """Lê 'quantidade' latências (>= 0) e retorna a lista."""
    latencias = []
    for i in range(quantidade):
        latencias.append(ler_decimal(f"Digite a latência do teste {i + 1} (ms): ", minimo=0))
    return latencias


def contar_adequadas(latencias):
    """Retorna (adequados, inadequados) de acordo com o limite."""
    adequados = 0
    inadequados = 0
    for latencia in latencias:
        if latencia <= LIMITE_ADEQUADO:
            adequados += 1
        else:
            inadequados += 1
    return adequados, inadequados


def main():
    latencias = ler_latencias(10)
    adequados, inadequados = contar_adequadas(latencias)
    media = sum(latencias) / len(latencias)

    print(f"Testes adequados: {adequados}")
    print(f"Testes com lentidão: {inadequados}")
    print(f"Média das latências: {media:.2f} ms")
    print(f"Maior latência: {max(latencias)} ms")


if __name__ == "__main__":
    main()
