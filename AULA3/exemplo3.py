nota1 = float(input('Digite a primeira nota: '))
nota2 = float(input('Digite a segunda nota: '))
media = (nota1 + nota2) /2

print(f'A sua média é: {media:.1f}')

match media:
    case >= 9:
        print('Aprovado com mérito')
    case >= 7:
        print('Aprovado')
    case >= 5:
        print('Recuperação')
    case < 5:
        print('Reprovado')


#if media >= 9:
#    print('Aprovado com mérito')
#elif media >= 7:
#    print('Aprovado')
#elif media >= 5:
#    print('em Recuperação')
#else:
#    print('Reprovado')