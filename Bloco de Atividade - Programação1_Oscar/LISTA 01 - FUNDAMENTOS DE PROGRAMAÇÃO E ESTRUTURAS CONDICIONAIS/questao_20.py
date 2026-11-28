"""
Questão 20 - Controle de entrada por idade.

Lê o nome e o ano de nascimento do participante, calcula a idade e informa
se ele pode entrar normalmente (18 anos ou mais) ou se precisa de um responsável.
Conceitos: expressão condicional e cálculo de idade.
"""

nome = input("Digite o nome do participante: ")
ano_nascimento = int(input("Digite o ano de nascimento: "))
ano_atual = int(input("Digite o ano atual: "))

if ano_atual < ano_nascimento:
    print("Anos inválidos. O ano atual não pode ser menor que o ano de nascimento.")
else:
    idade = ano_atual - ano_nascimento
    # As mensagens ficam sem ponto final, pois o ponto é colocado no print
    situacao = "pode entrar normalmente" if idade >= 18 else "precisa estar acompanhado por um responsável"

    print(f"{nome}, {idade} anos, {situacao}.")
