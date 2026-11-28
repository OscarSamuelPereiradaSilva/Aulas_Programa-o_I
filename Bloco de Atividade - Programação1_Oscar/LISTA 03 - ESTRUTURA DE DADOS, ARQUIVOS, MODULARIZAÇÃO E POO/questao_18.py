"""
Questão 18 - Equipamento mais caro.

Cadastra 5 equipamentos (nome e preço) em duas listas paralelas, exibe todos
e identifica o mais caro.
Conceitos: listas paralelas (o mesmo índice nas duas listas se refere ao mesmo
equipamento) e busca do maior valor.
"""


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


def cadastrar_equipamentos(quantidade):
    """Lê nomes e preços e retorna as duas listas (nomes, precos)."""
    nomes = []
    precos = []
    for i in range(quantidade):
        nomes.append(ler_texto(f"Digite o nome do equipamento {i + 1}: "))
        precos.append(ler_decimal(f"Digite o preço do equipamento {i + 1}: ", minimo=0))
    return nomes, precos


def encontrar_indice_maior(valores):
    """Retorna o índice do maior valor da lista (o primeiro, em caso de empate)."""
    indice_maior = 0
    for i in range(len(valores)):
        if valores[i] > valores[indice_maior]:
            indice_maior = i
    return indice_maior


def main():
    nomes, precos = cadastrar_equipamentos(5)

    for i in range(len(nomes)):
        print(f"{nomes[i]}: R$ {precos[i]:.2f}")

    indice = encontrar_indice_maior(precos)
    print(f"Equipamento mais caro: {nomes[indice]} (R$ {precos[indice]:.2f})")


if __name__ == "__main__":
    main()
