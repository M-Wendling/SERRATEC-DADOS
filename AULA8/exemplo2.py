try:
    numeros = [20,40,19]
    print(numeros[6])

except IndexError:
    print('Indice fora da faixa do vetor')

finally: #instrução para o usuário ou para o sistema realizar. pode colocar funções para encerrar a execução
    print('Feche os arquivos')

print('Fim de programa!')