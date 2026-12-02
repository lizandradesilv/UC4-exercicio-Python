preco = 150.00
quantidade = 3
desconto = 30.00
aliquota_imposto = 0.08
frete = 25.00
subtotal = preco * quantidade
valor_com_desconto = subtotal - desconto
imposto = valor_com_desconto * aliquota_imposto
total_final = valor_com_desconto + imposto + frete
print(f"Imposto: R$ {imposto:.2f}")
print(f"Total final: R$ {total_final:.2f}")
