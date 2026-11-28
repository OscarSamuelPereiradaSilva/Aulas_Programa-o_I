"""
Questão 27 - Frequência de letras em um arquivo.

Lê um arquivo de texto e conta quantas vezes cada letra aparece, ignorando
maiúsculas/minúsculas, números, espaços e pontuação.
Conceitos: leitura de arquivo, try/except (FileNotFoundError), dicionário
como contador, lower() e isalpha().
"""


def ler_arquivo(nome_arquivo):
    """Retorna o conteúdo do arquivo em minúsculas."""
    with open(nome_arquivo, "r") as arquivo:
        return arquivo.read().lower()


def contar_letras(texto):
    """Retorna um dicionário {letra: quantidade de ocorrências}."""
    frequencia = {}
    for caractere in texto:
        if caractere.isalpha():  # considera apenas letras
            frequencia[caractere] = frequencia.get(caractere, 0) + 1
    return frequencia


def main():
    nome_arquivo = input("Digite o nome do arquivo (.txt): ")

    try:
        conteudo = ler_arquivo(nome_arquivo)
    except FileNotFoundError:
        print("Arquivo não encontrado. Verifique o nome e tente novamente.")
        return

    frequencia = contar_letras(conteudo)
    for letra, quantidade in frequencia.items():
        print(f"{letra}: {quantidade}")


if __name__ == "__main__":
    main()
