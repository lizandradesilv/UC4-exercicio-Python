def eh_bissexto(ano: int) -> bool:
    return ano % 4 == 0 and (ano % 100 != 0 or ano % 400 == 0)


anos = [1900, 2000, 2024]

for ano in anos:
    status = "é bissexto" if eh_bissexto(ano) else "não é bissexto"
    print(f"{ano}: {status}")
