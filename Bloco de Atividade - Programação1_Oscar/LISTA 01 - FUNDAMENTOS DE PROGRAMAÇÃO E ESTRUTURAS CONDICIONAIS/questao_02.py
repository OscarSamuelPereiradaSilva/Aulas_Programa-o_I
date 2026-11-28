"""
Questão 2 - Distância percorrida a 30 m/s.

Lê o tempo de deslocamento em horas e calcula a distância percorrida em
metros, com velocidade constante de 30 m/s.
Conceitos: conversão de unidades e fórmula distância = velocidade x tempo.
"""

VELOCIDADE = 30  # velocidade em metros por segundo (m/s)

tempo_horas = float(input("Digite o tempo de deslocamento (em horas): "))

if tempo_horas < 0:
    print("Valor inválido. O tempo não pode ser negativo.")
else:
    # Converte horas em segundos, pois a velocidade está em m/s.
    # Como a velocidade já está em metros por segundo, o resultado sai em metros
    # (não é necessário multiplicar por 1000).
    tempo_segundos = tempo_horas * 3600
    distancia_metros = VELOCIDADE * tempo_segundos

    print(f"Distância total percorrida: {distancia_metros:.0f} metros")
