"""
Questão 27 - Login simples.

Lê usuário e senha e verifica se correspondem aos valores cadastrados.
Observação: guardar a senha direto no código serve apenas para fins didáticos;
em sistemas reais as senhas nunca ficam expostas no código.
"""

# Credenciais cadastradas (a comparação diferencia maiúsculas de minúsculas)
USUARIO_CADASTRADO = "Fesor"
SENHA_CADASTRADA = "D0m1No"

usuario = input("Digite o nome de usuário: ")
senha = input("Digite a senha: ")

# Os dois dados precisam estar corretos (operador and)
if usuario == USUARIO_CADASTRADO and senha == SENHA_CADASTRADA:
    print("Login realizado com sucesso.")
else:
    print("Usuário ou senha inválidos.")
