"""
Questão 29 - Notas de estudantes em arquivo CSV.

Lê nome e 2 notas de 10 estudantes, calcula a média, define a situação
(APROVADO se média >= 6,0), grava tudo em notas.csv e exibe quantos foram
aprovados e reprovados.
Correção: as notas são validadas (0 a 10) e o arquivo é gravado com o módulo
csv, que trata corretamente nomes com vírgula.
"""

import csv

ARQUIVO = "notas.csv"
MEDIA_APROVACAO = 6.0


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


def definir_situacao(media):
    """Retorna 'APROVADO' ou 'REPROVADO' conforme a média."""
    return "APROVADO" if media >= MEDIA_APROVACAO else "REPROVADO"


def cadastrar_estudantes(quantidade):
    """Lê os dados dos estudantes e retorna uma lista de dicionários."""
    estudantes = []
    for i in range(quantidade):
        nome = ler_texto(f"Digite o nome do estudante {i + 1}: ")
        nota1 = ler_decimal("Digite a primeira nota: ", minimo=0, maximo=10)
        nota2 = ler_decimal("Digite a segunda nota: ", minimo=0, maximo=10)

        media = (nota1 + nota2) / 2
        situacao = definir_situacao(media)

        print(f"Nome: {nome}, Nota 1: {nota1}, Nota 2: {nota2}, Média: {media:.2f}, Situação: {situacao}")
        estudantes.append({"nome": nome, "nota1": nota1, "nota2": nota2, "media": media, "situacao": situacao})
    return estudantes


def salvar_csv(estudantes):
    """Grava os estudantes no arquivo CSV."""
    with open(ARQUIVO, "w", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["nome", "nota1", "nota2", "media", "situacao"])
        for e in estudantes:
            escritor.writerow([e["nome"], e["nota1"], e["nota2"], f"{e['media']:.2f}", e["situacao"]])


def main():
    estudantes = cadastrar_estudantes(10)
    salvar_csv(estudantes)

    aprovados = 0
    for estudante in estudantes:
        if estudante["situacao"] == "APROVADO":
            aprovados += 1
    reprovados = len(estudantes) - aprovados

    print(f"Quantidade de aprovados: {aprovados}")
    print(f"Quantidade de reprovados: {reprovados}")


if __name__ == "__main__":
    main()
