quantidade = int (input("Quantos cadastros deseja analisar? "))

maior = 0
menor = 0
cont = 0

while cont < quantidade:
    idade = int (input("Digite a idade: "))
    
    if idade >= 18:
        maior += 1

    else:
        menor +=1 

    cont += 1
    
print(f'A quantidade de pessoas maiores de idade é: {maior}')
print(f'A quantidade de pessoas menores de idade é: {menor}')