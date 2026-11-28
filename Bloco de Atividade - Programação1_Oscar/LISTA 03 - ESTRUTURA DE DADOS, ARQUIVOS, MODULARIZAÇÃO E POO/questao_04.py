"""
Questão 4 - Lista de softwares.

Mostra uma lista de softwares, adiciona um novo software informado pelo
usuário no final e remove o segundo item da lista.
Conceitos: lista, append(), pop() com índice.
"""


def ler_texto(mensagem):
    """Lê um texto não vazio, repetindo até a entrada ser válida."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("O campo não pode ficar vazio.")


def main():
    softwares = ["Windows", "Office", "Antivírus", "Navegador", "Compactador"]
    print(f"Lista original: {softwares}")

    novo_software = ler_texto("Digite o nome do novo software: ")
    softwares.append(novo_software)  # adiciona no final da lista

    softwares.pop(1)  # remove o item de índice 1 (o segundo: "Office")

    print(f"Lista após as alterações: {softwares}")


if __name__ == "__main__":
    main()
