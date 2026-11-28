"""
Questão 11 - Manipulação de dicionário.

Cria o dicionário de um estudante e depois: atualiza o semestre,
adiciona o e-mail institucional e remove a idade.
Conceitos: alteração, inclusão e remoção (del) em dicionários.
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
        "semestre": ler_inteiro("Digite o semestre atual: ", minimo=1),
    }


def exibir_dicionario(dicionario):
    """Imprime cada par chave: valor do dicionário."""
    for chave, valor in dicionario.items():
        print(f"{chave}: {valor}")


def main():
    estudante = cadastrar_estudante()

    # Alterar: atribuir a uma chave existente substitui o valor
    estudante["semestre"] = ler_inteiro("Digite o novo semestre: ", minimo=1)

    # Adicionar: atribuir a uma chave nova cria o par
    estudante["email"] = input("Digite o e-mail institucional: ")

    # Remover: del apaga a chave e o valor
    del estudante["idade"]

    exibir_dicionario(estudante)


if __name__ == "__main__":
    main()
