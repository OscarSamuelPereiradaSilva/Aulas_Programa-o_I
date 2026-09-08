tempo_horas = float(input("Digite o tempo de deslocamento (em horas): "))
distancia_metros = 30 * (tempo_horas * 3600) * 1000 # Convertendo horas para segundos e multiplicando pela velocidade (30 m/s)

print(f"Distancia total percorrida: {distancia_metros: .0f} metros")