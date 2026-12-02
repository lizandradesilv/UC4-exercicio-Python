consumo_kwh = 210
valor_conta = consumo_kwh * (0.60 if consumo_kwh <= 150 else 0.85)
print(f"Valor da conta: R$ {valor_conta:.2f}")
