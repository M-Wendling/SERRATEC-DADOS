condicao = ["deficiente", "gestante", "idoso", "nenhuma"] #cria uma matriz, 1 em cada posição
nome = (input ("Digite seu nome: "))
fila = input("Você precisa de fila preferencial?(sim/nao)\n")

if fila == "sim":
    preferencial = (input("Qual é a sua fila?(deficiente, gestante, idoso, nenhuma)\n "))

    if preferencial == "deficiente":
        print(f"Você deve ir para fila {condicao[0]}.")

    elif preferencial == "gestante":
        print(f"Você deve ir para fila {condicao[1]}.")

    elif preferencial == "idoso":
        print(f"Você deve ir para fila de {condicao[2]}.")

    elif preferencial == "nenhuma":
        print(f"Você deve ir para fila normal")

else:
    fila == "nao"
    print(f"Você deve ir para fila normal")