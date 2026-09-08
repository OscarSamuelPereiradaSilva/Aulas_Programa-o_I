total_arquivos = 5776
grupo = 3
resto = total_arquivos % grupo
 
if resto == 0: 
     print(f"Os arquivos podem ser distribuidos igualmente em {total_arquivos // grupo} grupos.")
else: 
    print(f"Não é possivel distribuir igualmente. Sobrariam {resto} arquivo(s).")