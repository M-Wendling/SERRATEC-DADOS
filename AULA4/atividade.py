nome = input("nome do cliente: ")
saldo = float (input("Saldo do cliente: "))
saque = float (input("Valor do saque: "))

if saque <= 0:
    print("Valor do saque inválido")
elif saque > saldo:
    print("Saldo insuficiente")

else:
    saldo -= saque
    print (f"Saque realizado com sucesso. \nSaldo atual: R${saldo:.2f}")