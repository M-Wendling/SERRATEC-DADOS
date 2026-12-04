try:
    num = int(input("Digite um número: "))
    print(f"{100/num:.0f}")  # caso digite 0 o código é abortado e vai para except
    print("Continuação do programa...")

except ZeroDivisionError: #Erro se tentar dividir por 0
    print("Não é possível dividir número por zero!")

except ValueError: #Se digitar um número float ou letra
    print("Por favor, digite um número inteiro válido!")

except Exception: #Exception é um 'generico" para qualquer tipo de erro
    print("Por favor, digite um número inteiro válido!")

print("Fim do programa!")