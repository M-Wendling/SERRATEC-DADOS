import random #Importa a biblioteca random para randomizar números

numero_secreto = random.randint(1,10) #random.randint < randomizando números inteiros. Há outras opções
tentativas = 0

print("Tente acertar o número")

while True: #True está sendo usado para pausar com break quando o valor for encontrado
    palpite = int(input("Digite seu palpite: "))
    tentativas += 1

    if palpite == numero_secreto:
        print(f"Você acertou o número secreto em {tentativas} tentativas")
        break
    elif palpite < numero_secreto:
        print("Seu palpite foi menor que o número secreto, tente novamente")
    else:
        print("Seu palpite foi maior que o número secreto")