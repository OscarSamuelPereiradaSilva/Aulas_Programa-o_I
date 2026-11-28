"""
Questão 17 - Vogais e consoantes.

Lê 10 letras e conta quantas são vogais e quantas são consoantes.
Correção: o programa contava como consoante qualquer coisa que não fosse
vogal (números, símbolos) e, pior, uma entrada vazia ou com várias letras
("ae") era contada como vogal, pois "" in "aeiou" é verdadeiro. Agora só é
aceita exatamente uma letra.
"""

VOGAIS = "aeiouáàâãéêíóôõúü"


def ler_letra(mensagem):
    """Lê exatamente uma letra (em minúscula), repetindo até ser válida."""
    while True:
        letra = input(mensagem).strip().lower()
        if len(letra) == 1 and letra.isalpha():
            return letra
        print("Entrada inválida. Digite apenas uma letra.")


def contar_vogais_consoantes(quantidade):
    """Lê 'quantidade' letras e retorna (vogais, consoantes)."""
    vogais = 0
    consoantes = 0

    for i in range(quantidade):
        letra = ler_letra(f"Digite a letra {i + 1}: ")
        if letra in VOGAIS:
            vogais += 1
        else:
            consoantes += 1

    return vogais, consoantes


def main():
    vogais, consoantes = contar_vogais_consoantes(10)
    print(f"Quantidade de vogais: {vogais}")
    print(f"Quantidade de consoantes: {consoantes}")


if __name__ == "__main__":
    main()
