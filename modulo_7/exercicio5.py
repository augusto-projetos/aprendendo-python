# Issue 39
numeros = []

for _ in range(20):
    num = float(input('Digite um número: '))

    numeros.append(num)

numeros.sort()

print('\nNúmeros em ordem crescente:')
for i in range(20):
    print(numeros[i])