"""
Questão 15 - Média dos identificadores pares.

Calcula a média dos identificadores pares maiores que 0 e menores que 20
(ou seja, 2, 4, 6, ..., 18). O resultado esperado é 10,00.
Observação: os limites 0 e 20 NÃO entram no cálculo (comparação estrita);
se o enunciado incluir o 20, basta trocar "<" por "<=" na função.
"""

LIMITE_INFERIOR = 0   # exclusivo
LIMITE_SUPERIOR = 20  # exclusivo


def calcular_media_pares():
    """Retorna a média dos números pares entre os limites (exclusivos)."""
    soma = 0
    contador = 0

    for identificador in range(1, 21):
        eh_par = identificador % 2 == 0
        dentro_do_limite = LIMITE_INFERIOR < identificador < LIMITE_SUPERIOR
        if eh_par and dentro_do_limite:
            soma += identificador
            contador += 1

    return soma / contador


def main():
    print(f"Média dos identificadores: {calcular_media_pares():.2f}")


if __name__ == "__main__":
    main()
