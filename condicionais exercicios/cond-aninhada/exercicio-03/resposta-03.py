tipo_usuario = input("Digite o tipo de usuário(administrador, servidor ou operador):")
status_conta = input("Digite o status da conta(Ativa ou Bloqueada):")

if status_conta.lower() == "Ativa":
  if tipo_usuario.lower() == "Administrador":
      Print("Acesso Total.")
elif tipo_usuário.lower() == "Supervisor":
      print("Acesso gerencial.")
  else:
      print("Acesso Operacional.")

elif status_conta.lower() == "Bloqueada":
      print("Acesso negado. Conta bloqueada.")
else:
      print("status da conta invalido.")
