"""
Questão 13 - Verificação de chave em dicionário.

Lê os dados de uma disciplina e verifica se uma chave informada existe.
Conceitos: dicionário e operador 'in'.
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
        "periodo": input("Digite o período: "),
    }


def chave_existe(dicionario, chave):
    """Retorna True se a chave existir no dicionário."""
    return chave in dicionario


def main():
    disciplina = cadastrar_disciplina()
    chave = input("Digite o nome da chave que deseja verificar: ")

    if chave_existe(disciplina, chave):
        print("A chave existe.")
    else:
        print("A chave não foi encontrada.")


if __name__ == "__main__":
    main()
