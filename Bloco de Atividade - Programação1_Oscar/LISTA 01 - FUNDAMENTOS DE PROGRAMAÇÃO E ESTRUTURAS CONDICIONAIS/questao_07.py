"""
Questão 7 - Distribuição de arquivos em grupos.

Verifica se 5776 arquivos podem ser distribuídos igualmente em grupos de 3.
Conceitos: operador módulo (%) para o resto e divisão inteira (//).
"""

total_arquivos = 5776
grupo = 3

# O resto da divisão indica quantos arquivos sobram
resto = total_arquivos % grupo

if resto == 0:
    print(f"Os arquivos podem ser distribuídos igualmente em {total_arquivos // grupo} grupos.")
else:
    print(f"Não é possível distribuir igualmente. Sobrariam {resto} arquivo(s).")
