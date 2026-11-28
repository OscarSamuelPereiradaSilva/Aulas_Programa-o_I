"""
Questão 26 - Cadastro de equipamentos com pesquisa e arquivo JSON.

Cadastra até 100 equipamentos (patrimônio, modelo, ano, situação e setor),
lista todos, pesquisa por situação e grava os dados em equipamentos.json.
Correções: o ano passou a ser um número validado, a situação só aceita os
valores permitidos (sem diferenciar maiúsculas/minúsculas) e a resposta
"sim/não" é validada.
"""

import json
from datetime import date

ARQUIVO = "equipamentos.json"
LIMITE = 100
SITUACOES = ("ATIVO", "MANUTENÇÃO", "EMPRÉSTIMO", "BAIXADO")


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


def perguntar_sim_nao(mensagem):
    """Pergunta sim/não; retorna True para 'sim' e False para 'não'."""
    while True:
        resposta = input(mensagem).strip().lower()
        if resposta in ("sim", "s"):
            return True
        if resposta in ("não", "nao", "n"):
            return False
        print("Resposta inválida. Digite sim ou não.")


def ler_situacao(mensagem):
    """Lê uma situação válida (aceita minúsculas) e retorna em maiúsculas."""
    while True:
        situacao = input(mensagem).strip().upper()
        if situacao in SITUACOES:
            return situacao
        print("Situação inválida. Use: ATIVO, MANUTENÇÃO, EMPRÉSTIMO ou BAIXADO.")


def cadastrar_equipamento():
    """Lê os dados de um equipamento e retorna um dicionário."""
    return {
        "numero_patrimonio": ler_texto("Digite o número do patrimônio: "),
        "modelo": ler_texto("Digite o modelo: "),
        "ano": ler_inteiro("Digite o ano de fabricação: ", minimo=1900, maximo=date.today().year),
        "situacao": ler_situacao("Digite a situação (ATIVO, MANUTENÇÃO, EMPRÉSTIMO, BAIXADO): "),
        "setor": ler_texto("Digite o setor onde está instalado: "),
    }


def pesquisar_por_situacao(equipamentos, situacao):
    """Retorna a lista de equipamentos com a situação informada."""
    encontrados = []
    for equipamento in equipamentos:
        if equipamento["situacao"] == situacao:
            encontrados.append(equipamento)
    return encontrados


def salvar_json(equipamentos):
    """Grava a lista de equipamentos no arquivo JSON."""
    with open(ARQUIVO, "w") as arquivo:
        # indent=4 deixa o arquivo organizado; ensure_ascii=False mantém os acentos
        json.dump(equipamentos, arquivo, ensure_ascii=False, indent=4)


def main():
    equipamentos = []

    while len(equipamentos) < LIMITE:
        equipamentos.append(cadastrar_equipamento())

        if len(equipamentos) == LIMITE:
            print("Limite de equipamentos atingido.")
            break
        if not perguntar_sim_nao("Deseja cadastrar um novo equipamento? (sim/não): "):
            break

    print("Equipamentos cadastrados:")
    for equipamento in equipamentos:
        print(equipamento)

    situacao = ler_situacao("Digite uma situação para pesquisa: ")
    encontrados = pesquisar_por_situacao(equipamentos, situacao)

    for equipamento in encontrados:
        print(equipamento)
    print(f"Quantidade de equipamentos encontrados: {len(encontrados)}")

    salvar_json(equipamentos)


if __name__ == "__main__":
    main()
