'''Ler uma lista de 10 números e mostre-os na ordem invertida.'''
'''
list = [1,2,3,4,5,6,7,8,9,10]

print(list[::-1])'''

lista = [1,2,3,4,5,6,7,8,9,10]
nova_lista= []

for i in lista[::-1]:
    nova_lista.append(i)

print (nova_lista)