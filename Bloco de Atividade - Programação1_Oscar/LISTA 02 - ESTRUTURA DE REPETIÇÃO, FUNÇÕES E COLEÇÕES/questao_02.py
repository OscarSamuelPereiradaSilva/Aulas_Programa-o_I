"""
Questão 2 - Criação de listas.

Cria três listas: números de 1 a 10, nomes de disciplinas e anos
(ingresso e atual, informados pelo usuário).
Conceitos: listas, range() e list().
"""


def ler_inteiro(mensagem):
    """Lê um número inteiro do usuário, repetindo até a entrada ser válida."""
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")


def main():
    # range(1, 11) gera de 1 até 10; list() converte o resultado em lista
    lista_numeros = list(range(1, 11))
    lista_disciplinas = [
        "Algoritmos e Programação",
        "Estrutura de Dados",
        "Banco de Dados",
        "Engenharia de Software",
    ]

    ano_ingresso = ler_inteiro("Digite o ano de ingresso na graduação: ")
    ano_atual = ler_inteiro("Digite o ano atual: ")
    lista_anos = [ano_ingresso, ano_atual]

    print(f"Números de 1 a 10: {lista_numeros}")
    print(f"Disciplinas: {lista_disciplinas}")
    print(f"Anos: {lista_anos}")


if __name__ == "__main__":
    main()
