'''4)Ler uma lista com 4 notas, em seguida o programa deve exibir as notas e a média.'''
media = [6.5, 10, 9.5, 5.5]
total = 0

print(f'Suas notas foram {media}')

for i in media:
    total += i

print(f'Sua média é: {total / 4:.2f}')