idade = 20
ingresso_vip_valido = True
convidado_especial = False
pode_entrar = (idade >= 18 and ingresso_vip_valido) or convidado_especial
print(pode_entrar)
