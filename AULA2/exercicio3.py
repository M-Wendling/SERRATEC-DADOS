hora = float (input ('Quantidade de horas trabalhas: '))
hextra = float (input ('Quantidade de horas extras trabalhas: '))
#calculo de horas normais
calculo1 = hora * 10
#calculo de horas extras
calextra = hextra * 15
total = calculo1 + calextra

print(f'O Salario anual de horas do colaborador é R${calculo1:.2f} e R${calextra:.2f} em horas extras ')
print(f'O salário total do colaborador é R${total:.2f}')