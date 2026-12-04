'''Escreva um programa que remova todos os elementos ímpares de uma lista.'''
numeros=[1,2,3,4,5,6,7,8,9,10]
impares=[]

'''for i in numeros:
    if i%2==0:
        print(i)'''

for i in numeros:
    if i % 2 != 1:
        impares.append(i)
        
print(impares)

'''
numeros = [10, 45 ,78,87, 29 ,91]

for i in numeros[:] :
    if i%2 != 0:
        numeros.remove(i)

print(f"{numeros}")
'''