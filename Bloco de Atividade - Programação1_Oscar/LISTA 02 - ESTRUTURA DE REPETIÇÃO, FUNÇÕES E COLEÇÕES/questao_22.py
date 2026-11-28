"""
Questão 22 - Cadastro de estudante.

Lê nome, matrícula e curso de um estudante e confirma o cadastro.
Conceitos: entrada de dados, f-string e funções.
"""


def cadastrar_estudante():
    """Lê os dados do estudante e retorna o dicionário correspondente."""
    return {
        "nome": input("Digite o nome do estudante: "),
        "matricula": input("Digite a matrícula: "),
        "curso": input("Digite o curso: "),
    }


def main():
    estudante = cadastrar_estudante()
    print(f"Estudante {estudante['nome']} cadastrado com sucesso.")


if __name__ == "__main__":
    main()
