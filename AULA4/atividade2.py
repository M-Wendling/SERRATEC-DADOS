idade = int (input("Digite a idade: "))
possui_cnh = True

'''if idade >= 18 and (not possui_habilitacao):
    print("Pode dirigir")
else:
    print("Não pode dirigir")'''

print("pode dirigir" if idade >=18 and possui_cnh else ("Não pode dirigir"))

