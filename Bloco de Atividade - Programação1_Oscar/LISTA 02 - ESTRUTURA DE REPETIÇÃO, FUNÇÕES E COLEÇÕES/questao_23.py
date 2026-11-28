"""
Questão 23 - Comparação de matrículas.

Compara a quantidade de alunos de dois cursos, exibe o resultado e o grava
em um arquivo de texto.
Conceitos: if/elif/else, funções e escrita de arquivo com 'with open'.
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


def comparar_cursos(curso1, curso2):
    """Retorna a mensagem indicando qual curso tem mais alunos."""
    if curso1 > curso2:
        return "O Curso 1 possui mais alunos."
    elif curso2 > curso1:
        return "O Curso 2 possui mais alunos."
    return "Os dois cursos possuem a mesma quantidade de alunos."


def salvar_resultado(resultado, nome_arquivo):
    """Grava o resultado em um arquivo de texto (modo 'w' sobrescreve)."""
    with open(nome_arquivo, "w") as arquivo:
        arquivo.write(resultado)


def main():
    curso1 = ler_inteiro("Digite a quantidade de alunos do Curso 1: ", minimo=0)
    curso2 = ler_inteiro("Digite a quantidade de alunos do Curso 2: ", minimo=0)

    resultado = comparar_cursos(curso1, curso2)
    print(resultado)
    salvar_resultado(resultado, "resultado_matriculas.txt")


if __name__ == "__main__":
    main()
