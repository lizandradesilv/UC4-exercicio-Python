cinto_afivelado = False
velocidade = 25
porta_motorista_aberta = False
alarme = (not cinto_afivelado) and (velocidade > 20 or porta_motorista_aberta)
print(alarme)
