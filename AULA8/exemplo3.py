try:
    idade = int(input('Digite a sua idade: '))

    if idade > 0 and idade < 130:
        print(f'Usuário tem {idade} anos!')
    elif idade >= 130:
        print('Dado inválido. Idade maior ou igual a 130 anos.')

except ValueError:
    print('Entrada inválida! Você digitou uma letra')


'''
import traceback
try:
    idade = int(input("Digite a idade:"))
    if idade < 0  or idade > 130:
         raise ValueError("Idade deve ser entre 0 e 130!")
    print("idade correta!")
    print("Continuando programa......")
except ValueError as erro:
     if "invalid literal for int()" in str(erro):
         print("Você digitou um caracter")
     else:
        print("Erro:", erro)
               
     #traceback.print_exc()
'''