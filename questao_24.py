s1 = float(input("Digite a medição do sensor 1: "))
s2 = float(input("Digite a medição do sensor 2: "))
s3 = float(input("Digite a medição do sensor 3: "))
s4 = float(input("Digite a medição do sensor 4: "))
s5 = float(input("Digite a medição do sensor 5: "))

validas = [m for m in (s1, s2, s3, s4, s5) if 0 < m < 1000]

if validas:
    print(f"Média das medições válidas: {sum(validas) / len(validas):.2f}")
else:
    print("Nenhuma medição válida foi registrada.")

    