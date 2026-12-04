paises = ['Brasil', 'Estados Unidos', 'China', 'Chile', 'Bolívia']
pais = input('Insira o país que será removido: ')

'''if pais in paises:
    paises.remove(pais)
print (paises)'''

for i in paises:
    if i.lower() == pais.lower():
        paises.remove(i)
        print(paises)
        break
else:
    print('País não encontrado')
