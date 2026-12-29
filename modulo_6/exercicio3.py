# Issue 32
numeros = []
numeros_x3 = []

for i in range(1, 21):
    while True:
        try:
            num = int(input('Digite um número inteiro: '))
            break
        except ValueError:
            print('Digite um número INTEIRO, tente novamente.')

    numeros.append(num)
    num_x3 = num * 3
    numeros_x3.append(num_x3)

print('\nNúmeros digitados:')
print(*numeros, sep=', ')

print('\nImprimindo os números digitados multiplicados por 3:')
print(*numeros_x3, sep=', ')