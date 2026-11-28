"""
Questão 25 - Sublista de tempos.

Dada uma lista de tempos, cria uma sublista apenas com os valores que estão
dentro de um intervalo (limite inferior e superior, ambos inclusos).
Conceitos: lista, laço for e comparação encadeada.
"""


def filtrar_intervalo(tempos, limite_inferior, limite_superior):
    """Retorna os tempos dentro do intervalo [limite_inferior, limite_superior]."""
    sublista = []
    for tempo in tempos:
        if limite_inferior <= tempo <= limite_superior:
            sublista.append(tempo)
    return sublista


def main():
    tempos = [15, 22, 35, 48, 60, 75, 90, 120]
    sublista = filtrar_intervalo(tempos, 35, 75)
    print(sublista)  # esperado: [35, 48, 60, 75]


if __name__ == "__main__":
    main()
