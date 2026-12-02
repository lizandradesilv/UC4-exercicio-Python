distancia = 420
litros_inicio = 55
litros_final = 20
preco_litro = 5.80
litros_consumidos = litros_inicio - litros_final
consumo_medio = distancia / litros_consumidos
custo_total = litros_consumidos * preco_litro
print(f"Consumo médio: {consumo_medio:.2f} km/l")
print(f"Custo total: R$ {custo_total:.2f}")
