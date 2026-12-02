frutas = ["morango", "tangerina", "abacaxi", "uva"]

for i in range(len(frutas)): #função len retorna o tamanho do vetor/lista
    #range está limitado ao número da lista frutas indicado pelo len
    print (i , frutas[i]) #i está enumerado cada item da lista

#função enumerate
for indice, fruta in enumerate(frutas): #enumerate está substituindo o range com len. 
    print(indice, fruta)
