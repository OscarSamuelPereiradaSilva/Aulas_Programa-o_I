"""
Questão 21 - Correção de prova (gabarito).

Lê o gabarito de 25 questões (A a E) e as respostas de um estudante, e exibe a
quantidade de acertos, de erros e o percentual de aproveitamento.
Correção: as letras são validadas (só A, B, C, D ou E são aceitas).
"""

TOTAL_QUESTOES = 25
ALTERNATIVAS = ("A", "B", "C", "D", "E")


def ler_alternativa(mensagem):
    """Lê uma alternativa (A a E), repetindo até ser válida."""
    while True:
        resposta = input(mensagem).strip().upper()
        if resposta in ALTERNATIVAS:
            return resposta
        print("Resposta inválida. Digite uma letra de A a E.")


def ler_respostas(quantidade, modelo_mensagem):
    """Lê 'quantidade' respostas; {n} na mensagem é trocado pelo número da questão."""
    respostas = []
    for i in range(quantidade):
        respostas.append(ler_alternativa(modelo_mensagem.format(n=i + 1)))
    return respostas


def contar_acertos(gabarito, respostas):
    """Compara as respostas com o gabarito e retorna a quantidade de acertos."""
    acertos = 0
    for i in range(len(gabarito)):
        if respostas[i] == gabarito[i]:
            acertos += 1
    return acertos


def main():
    gabarito = ler_respostas(TOTAL_QUESTOES, "Digite a resposta correta da questão {n} (A-E): ")
    respostas = ler_respostas(TOTAL_QUESTOES, "Digite a resposta do estudante para a questão {n} (A-E): ")

    acertos = contar_acertos(gabarito, respostas)
    erros = TOTAL_QUESTOES - acertos
    percentual = (acertos / TOTAL_QUESTOES) * 100

    print(f"Quantidade de acertos: {acertos}")
    print(f"Quantidade de erros: {erros}")
    print(f"Percentual de aproveitamento: {percentual:.2f}%")


if __name__ == "__main__":
    main()
