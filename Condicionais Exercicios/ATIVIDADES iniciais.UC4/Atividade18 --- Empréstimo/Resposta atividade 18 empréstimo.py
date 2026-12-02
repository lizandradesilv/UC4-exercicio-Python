renda = 4800.00
renda_fiador = 8500.00
negativado = False
aprovado = (renda > 5000 or renda_fiador > 8000) and not negativado
print(aprovado)
