"""
Questão 22 - Linguagens conhecidas por dois alunos (conjuntos).

Lê as linguagens de programação que o Aluno A e o Aluno B conhecem e exibe a
interseção, a união e a diferença entre os dois conjuntos.
Conceitos: set (conjunto, sem elementos repetidos) e operadores & | -.
Observação: o conjunto diferencia maiúsculas de minúsculas ("Python" e
"python" seriam elementos diferentes).
"""


def ler_inteiro(mensagem, minimo=None, maximo=None):
    """Lê um número inteiro, repetindo até a entrada ser válida."""
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")
            continue
        if minimo is not None and valor < minimo:
            print(f"O valor deve ser maior ou igual a {minimo}.")
        elif maximo is not None and valor > maximo:
            print(f"O valor deve ser menor ou igual a {maximo}.")
        else:
            return valor


def ler_texto(mensagem):
    """Lê um texto não vazio, repetindo até a entrada ser válida."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("O campo não pode ficar vazio.")


def ler_linguagens(aluno):
    """Lê as linguagens de um aluno e retorna um conjunto."""
    quantidade = ler_inteiro(f"Quantas linguagens o Aluno {aluno} conhece? ", minimo=0)
    linguagens = set()
    for i in range(quantidade):
        linguagens.add(ler_texto(f"Digite a linguagem {i + 1} do Aluno {aluno}: "))
    return linguagens


def main():
    linguagens_a = ler_linguagens("A")
    linguagens_b = ler_linguagens("B")

    # sorted() mostra os elementos em ordem alfabética (o set não tem ordem fixa)
    print(f"Linguagens do Aluno A: {sorted(linguagens_a)}")
    print(f"Linguagens do Aluno B: {sorted(linguagens_b)}")
    print(f"Linguagens conhecidas por ambos: {sorted(linguagens_a & linguagens_b)}")
    print(f"Linguagens conhecidas por pelo menos um: {sorted(linguagens_a | linguagens_b)}")
    print(f"Linguagens conhecidas apenas pelo Aluno A: {sorted(linguagens_a - linguagens_b)}")

    total = len(linguagens_a | linguagens_b)
    print(f"Quantidade de linguagens diferentes identificadas: {total}")


if __name__ == "__main__":
    main()
