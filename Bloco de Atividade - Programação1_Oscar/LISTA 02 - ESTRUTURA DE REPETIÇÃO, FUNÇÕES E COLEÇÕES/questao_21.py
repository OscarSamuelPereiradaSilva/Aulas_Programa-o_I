"""
Questão 21 - Carga horária de estudo.

Lê as horas de estudo planejadas para três disciplinas e exibe o total,
rejeitando valores negativos.
Conceitos: funções, validação de entrada e try/except.
"""


def ler_horas(disciplina):
    """Lê as horas de estudo (>= 0) de uma disciplina."""
    while True:
        try:
            horas = float(input(f"Digite a quantidade de horas de estudo para {disciplina}: "))
        except ValueError:
            print("Entrada inválida. Digite um número.")
            continue
        if horas < 0:
            print("Valores inválidos. Digite um valor maior ou igual a zero.")
            continue
        return horas


def main():
    h1 = ler_horas("Programação")
    h2 = ler_horas("Banco de Dados")
    h3 = ler_horas("Redes de Computadores")

    print(f"Carga horária total planejada: {h1 + h2 + h3} horas")


if __name__ == "__main__":
    main()
