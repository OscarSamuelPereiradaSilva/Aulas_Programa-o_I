"""
Questão 19 - Médias e situação de estudantes.

Cadastra estudantes com duas notas, calcula a média e informa a situação
(Aprovado se média >= 7,0).
Conceitos: dicionário aninhado, funções e expressão condicional.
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


def calcular_media(nota1, nota2):
    """Retorna a média aritmética de duas notas."""
    return (nota1 + nota2) / 2


def cadastrar_estudantes(quantidade):
    """Retorna {nome: {'nota1': x, 'nota2': y, 'media': z}}."""
    estudantes = {}
    for _ in range(quantidade):
        nome = input("Digite o nome do estudante: ")
        nota1 = ler_nota("Digite a nota 1: ")
        nota2 = ler_nota("Digite a nota 2: ")
        estudantes[nome] = {
            "nota1": nota1,
            "nota2": nota2,
            "media": calcular_media(nota1, nota2),
        }
    return estudantes


def exibir_estudantes(estudantes):
    """Imprime as notas, a média e a situação de cada estudante."""
    for nome, dados in estudantes.items():
        situacao = "Aprovado" if dados["media"] >= 7.0 else "Reprovado"
        print(f"Aluno: {nome}")
        print(f"Nota 1: {dados['nota1']}")
        print(f"Nota 2: {dados['nota2']}")
        print(f"Média: {dados['media']:.2f}")
        print(f"Situação: {situacao}")


def main():
    quantidade = ler_inteiro("Quantos estudantes deseja cadastrar? ", minimo=0)
    estudantes = cadastrar_estudantes(quantidade)
    exibir_estudantes(estudantes)


if __name__ == "__main__":
    main()
