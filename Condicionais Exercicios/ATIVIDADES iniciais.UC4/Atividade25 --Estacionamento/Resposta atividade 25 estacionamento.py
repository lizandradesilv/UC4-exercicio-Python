capacidade = 100
vagas_ocupadas = 100

mensagem = (
    f"Vagas Disponíveis: {capacidade - vagas_ocupadas}"
    if vagas_ocupadas < capacidade
    else "Estacionamento Lotado"
)

print(mensagem)
