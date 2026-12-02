valor_compra = 250.00
e_prime = True
frete = 0.00 if valor_compra >= 250.00 else (10.00 if e_prime else 25.00)
print(f"Frete: R$ {frete:.2f}")
