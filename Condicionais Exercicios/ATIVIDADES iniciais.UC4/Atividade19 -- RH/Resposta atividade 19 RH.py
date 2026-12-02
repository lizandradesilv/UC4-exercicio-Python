sabe_python = True
sabe_java = False
anos_experiencia = 3
reside_fora_estado = False
compativel = (sabe_python or sabe_java) and anos_experiencia >= 3 and not reside_fora_estado
print(compativel)
