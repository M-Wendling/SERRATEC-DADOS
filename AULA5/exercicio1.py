num = int(input("Digite um número para ver sua tabuada: "))
conta = 1

while conta <=10 :
    
    tabuada = num * conta 
    print(f"{num}x{conta}={tabuada}")
    conta += 1