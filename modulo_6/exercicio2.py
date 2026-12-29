# Issue 31
numeros = []

for i in range(1, 16):
    num = float(input('Digite um número: '))
    numeros.append(num)

numeros.reverse()
print('\nImprimindo na ordem reversa digitada:')
print(*numeros, sep=', ')