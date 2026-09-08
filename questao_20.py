nome = input("Digite o nome do participante: ")
ano_nascimento = int(input("Digite o ano de nascimento: "))
ano_atual = int(input("Digite o ano atual: "))

idade = ano_atual - ano_nascimento
situacao = "Pode entrar normalmente." if idade >= 18 else "Precisa estar acompanhado por um responsável."

print(f"{nome}, {idade} anos, {situacao}.")

