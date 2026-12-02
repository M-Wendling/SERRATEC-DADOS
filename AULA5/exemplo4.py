max_tentativas = 3
tentativas = 0

while tentativas < max_tentativas:
    senha = input("Digite a senha: ")
    tentativas += 1

    if senha == "123":
        print(f"Acesso liberado na {tentativas}ª tentativa!")
        break
    else:
        restantes = max_tentativas - tentativas
        if restantes > 0:
            print(f"Senha incorreta. Tentativas restantes: {restantes}")
else:
    print("Número máximo de tentativas atingido.")