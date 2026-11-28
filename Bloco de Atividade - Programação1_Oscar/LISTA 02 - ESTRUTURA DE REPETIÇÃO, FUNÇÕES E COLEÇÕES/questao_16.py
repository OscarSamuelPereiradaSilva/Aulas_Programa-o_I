"""
Questão 16 - Situação de estudantes pela nota final.

Cadastra estudantes (nome e nota final) em um dicionário e exibe a situação:
Aprovado (nota >= 7,0) ou Reprovado.
Conceitos: dicionário, expressão condicional e funções.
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


def ler_nota(mensagem):
    """Lê uma nota entre 0 e 10, repetindo até a entrada ser válida."""
    while True:
        try:
            nota = float(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número.")
            continue
        if 0 <= nota <= 10:
            return nota
        print("A nota deve estar entre 0 e 10.")


def cadastrar_estudantes(quantidade):
    """Retorna um dicionário {nome: nota final} com 'quantidade' estudantes."""
    estudantes = {}
    for _ in range(quantidade):
        nome = input("Digite o nome do estudante: ")
        estudantes[nome] = ler_nota("Digite a nota final: ")
    return estudantes


def definir_situacao(nota):
    """Retorna 'Aprovado' se a nota for >= 7,0; caso contrário, 'Reprovado'."""
    return "Aprovado" if nota >= 7.0 else "Reprovado"


def main():
    quantidade = ler_inteiro("Quantos estudantes deseja cadastrar? ", minimo=0)
    estudantes = cadastrar_estudantes(quantidade)

    for nome, nota in estudantes.items():
        print(f"Nome: {nome}")
        print(f"Nota: {nota}")
        print(f"Situação: {definir_situacao(nota)}")


if __name__ == "__main__":
    main()
