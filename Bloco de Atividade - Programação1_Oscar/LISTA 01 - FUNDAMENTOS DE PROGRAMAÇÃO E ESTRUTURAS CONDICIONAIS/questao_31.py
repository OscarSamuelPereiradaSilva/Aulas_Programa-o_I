"""
Questão 31 - Ano bissexto.

Um ano é bissexto se for divisível por 400, ou se for divisível por 4 e
não divisível por 100.
Exemplos: 2000 e 2024 são bissextos; 1900 e 2023 não são.
"""

ano = int(input("Digite o ano: "))

if ano <= 0:
    print("Ano inválido. Digite um ano maior que zero.")
else:
    # Une as duas regras em uma única condição, evitando repetir o print
    bissexto = ano % 400 == 0 or (ano % 4 == 0 and ano % 100 != 0)

    if bissexto:
        print(f"{ano} é bissexto.")
    else:
        print(f"{ano} não é bissexto.")
