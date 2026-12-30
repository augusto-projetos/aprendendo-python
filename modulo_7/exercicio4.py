# Issue 38
numeros_pares = []
numeros_impares = []

for _ in range(10):
    while True:
        try:
            num = int(input('Digite um número inteiro: '))

            while num == 0:
                print('O número 0 não é aceito.\n')
                num = int(input('Digite um número inteiro: '))

            break
        except ValueError:
            print('Somente números INTEIROS são permitidos.')

    if num % 2 == 0:
        numeros_pares.append(num)
    else:
        numeros_impares.append(num)

print(f'\nNúmeros Pares:')
print(*numeros_pares, sep=', ')

print(f'\nNúmeros Ímpares:')
print(*numeros_impares, sep=', ')