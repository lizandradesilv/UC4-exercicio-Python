codigo_digitado = "1024"
codigo_sistema = 1024
# Comparação direta entre str e int não é válida com ==? Ela retorna False.
print(codigo_digitado == codigo_sistema)
# Para comparar comprimento e número, use len().
print(len(codigo_digitado) > codigo_sistema)
# Convertendo o texto para inteiro, os valores ficam iguais.
print(int(codigo_digitado) == codigo_sistema)
