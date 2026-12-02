texto = input("Digite uma palavra: ")
texto_invert = ""

for letra in texto:
    texto_invert = letra + texto_invert
    print(texto_invert)
if texto == texto_invert:
    print("É um palíndromo")
else:
    print("Não é palindromo")