media = 5.8
status = "Aprovado" if media >= 7.0 else ("Reprovado" if media < 5.0 else "Recuperação")
print(status)
