"""
Questão 34 - Equipamentos em manutenção (CSV).

Cadastra equipamentos com o custo estimado de reparo, exibe todos, mostra o de
maior custo e grava os dados no arquivo equipamentos_manutencao.csv.
Conceitos: lista de dicionários, módulo csv e funções.
Correção: custo não pode ser negativo e a resposta "sim/não" é validada.
"""

import csv

ARQUIVO = "equipamentos_manutencao.csv"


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


def perguntar_sim_nao(mensagem):
    """Pergunta sim/não; retorna True para 'sim' e False para 'não'."""
    while True:
        resposta = input(mensagem).strip().lower()
        if resposta in ("sim", "s"):
            return True
        if resposta in ("não", "nao", "n"):
            return False
        print("Resposta inválida. Digite sim ou não.")


def cadastrar_equipamentos():
    """Lê equipamentos até o usuário não querer mais; retorna a lista."""
    equipamentos = []

    continuar = True
    while continuar:
        nome = ler_texto("Digite o nome do equipamento: ")
        custo = ler_decimal("Digite o custo estimado do reparo: ", minimo=0)
        equipamentos.append({"nome": nome, "custo": custo})
        continuar = perguntar_sim_nao("Deseja cadastrar outro equipamento? (sim/não): ")

    return equipamentos


def encontrar_maior_custo(equipamentos):
    """Retorna o equipamento com o maior custo estimado."""
    maior = equipamentos[0]
    for equipamento in equipamentos:
        if equipamento["custo"] > maior["custo"]:
            maior = equipamento
    return maior


def salvar_csv(equipamentos):
    """Grava os equipamentos no arquivo CSV."""
    with open(ARQUIVO, "w", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["nome", "custo"])
        for equipamento in equipamentos:
            escritor.writerow([equipamento["nome"], equipamento["custo"]])


def main():
    equipamentos = cadastrar_equipamentos()

    print("Equipamentos cadastrados:")
    for equipamento in equipamentos:
        print(f"{equipamento['nome']}: R$ {equipamento['custo']:.2f}")

    maior = encontrar_maior_custo(equipamentos)
    print(f"Equipamento com maior custo estimado: {maior['nome']} (R$ {maior['custo']:.2f})")

    salvar_csv(equipamentos)


if __name__ == "__main__":
    main()
