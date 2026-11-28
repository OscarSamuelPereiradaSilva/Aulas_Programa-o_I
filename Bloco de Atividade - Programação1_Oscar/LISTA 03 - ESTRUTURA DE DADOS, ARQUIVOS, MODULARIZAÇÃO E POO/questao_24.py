"""
Questão 24 - Notas com média ponderada e arquivo CSV.

Lê nome e 3 notas de 10 estudantes, calcula a média ponderada (pesos 3, 4 e 3),
grava tudo no arquivo notas_desempenho.csv e exibe o estudante de maior média.
Correção: o arquivo agora é gravado com o módulo csv, que trata corretamente
nomes com vírgula (a escrita manual quebraria as colunas).
"""

import csv

ARQUIVO = "notas_desempenho.csv"


def ler_texto(mensagem):
    """Lê um texto não vazio, repetindo até a entrada ser válida."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("O campo não pode ficar vazio.")


def ler_decimal(mensagem, minimo=None, maximo=None):
    """Lê um número decimal, repetindo até a entrada ser válida."""
    while True:
        try:
            valor = float(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número.")
            continue
        if minimo is not None and valor < minimo:
            print(f"O valor deve ser maior ou igual a {minimo}.")
        elif maximo is not None and valor > maximo:
            print(f"O valor deve ser menor ou igual a {maximo}.")
        else:
            return valor


def calcular_media(nota1, nota2, nota3):
    """Retorna a média ponderada: (n1 x 3 + n2 x 4 + n3 x 3) / 10."""
    return (nota1 * 3 + nota2 * 4 + nota3 * 3) / 10


def cadastrar_estudantes(quantidade):
    """Lê os dados dos estudantes e retorna uma lista de dicionários."""
    estudantes = []
    for i in range(quantidade):
        nome = ler_texto(f"Digite o nome do estudante {i + 1}: ")
        nota1 = ler_decimal("Digite a nota da Avaliação 1: ", minimo=0, maximo=10)
        nota2 = ler_decimal("Digite a nota da Avaliação 2: ", minimo=0, maximo=10)
        nota3 = ler_decimal("Digite a nota da Avaliação 3: ", minimo=0, maximo=10)
        media = calcular_media(nota1, nota2, nota3)

        print(f"{nome} - Nota 1: {nota1}, Nota 2: {nota2}, Nota 3: {nota3}, Média: {media:.2f}")
        estudantes.append({"nome": nome, "nota1": nota1, "nota2": nota2, "nota3": nota3, "media": media})
    return estudantes


def salvar_csv(estudantes):
    """Grava os estudantes no arquivo CSV (newline='' evita linhas em branco no Windows)."""
    with open(ARQUIVO, "w", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["nome", "nota1", "nota2", "nota3", "media"])
        for e in estudantes:
            escritor.writerow([e["nome"], e["nota1"], e["nota2"], e["nota3"], f"{e['media']:.2f}"])


def encontrar_maior_media(estudantes):
    """Retorna o estudante com a maior média."""
    melhor = estudantes[0]
    for estudante in estudantes:
        if estudante["media"] > melhor["media"]:
            melhor = estudante
    return melhor


def main():
    estudantes = cadastrar_estudantes(10)
    salvar_csv(estudantes)

    melhor = encontrar_maior_media(estudantes)
    print(f"Estudante com maior média: {melhor['nome']} ({melhor['media']:.2f})")


if __name__ == "__main__":
    main()
