"""
Questão 15 - Dicionário de disciplina.

Lê os dados de uma disciplina, guarda em um dicionário e exibe cada campo.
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


def cadastrar_disciplina():
    """Lê os dados da disciplina e retorna um dicionário."""
    return {
        "nome": input("Digite o nome da disciplina: "),
        "professor": input("Digite o nome do professor: "),
        "carga_horaria": ler_inteiro("Digite a carga horária: ", minimo=1),
        "quantidade_alunos": ler_inteiro("Digite a quantidade de alunos: ", minimo=0),
        "situacao": input("Digite a situação (Ativa/Inativa): "),
    }


def main():
    disciplina = cadastrar_disciplina()
    for chave, valor in disciplina.items():
        print(f"{chave}: {valor}")


if __name__ == "__main__":
    main()
