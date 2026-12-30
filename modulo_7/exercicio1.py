# Issue 35
numeros = []
somatorio = 0

for i in range(0, 5):
    num = float(input('Digite um número aleatório: '))

    numeros.append(num)
    somatorio += num

print(f'\nSomatório dos números digitados: {somatorio}')
print('Números digitados: ', end='')
print(*numeros, sep=', ')

# print(f"Números digitados: {', '.join(str(n) for n in numeros)}")