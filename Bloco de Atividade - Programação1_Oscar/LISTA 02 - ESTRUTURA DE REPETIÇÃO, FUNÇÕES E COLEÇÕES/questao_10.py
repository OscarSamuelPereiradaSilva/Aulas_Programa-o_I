"""
Questão 10 - Dicionário de estudante.

Lê os dados de um estudante, guarda em um dicionário e exibe cada campo.
Conceitos: dicionário, método items() e funções.
"""


def ler_inteiro(mensagem, minimo=None):
    """Lê um inteiro do usuário, repetindo até a entrada ser válida."""
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")
            continue
        if minimo is not None and valor < minimo:
            print(f"O valor deve ser maior ou igual a {minimo}.")
            continue
        return valor


def cadastrar_estudante():
    """Lê os dados do estudante e retorna um dicionário."""
    return {
        "nome": input("Digite o nome: "),
        "matricula": input("Digite a matrícula: "),
        "idade": ler_inteiro("Digite a idade: ", minimo=1),
        "curso": input("Digite o curso: "),
        "semestre": ler_inteiro("Digite o semestre: ", minimo=1),
    }


def exibir_dicionario(dicionario):
    """Imprime cada par chave: valor do dicionário."""
    for chave, valor in dicionario.items():
        print(f"{chave}: {valor}")


def main():
    estudante = cadastrar_estudante()
    exibir_dicionario(estudante)


if __name__ == "__main__":
    main()
