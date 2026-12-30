# Issue 37
numeros = []
numeros_x5 = []

for _ in range(10):
    num = float(input('Digite um número: '))
    num_x5 = num * 5

    numeros.append(num)
    numeros_x5.append(num_x5)

print(f"{'Números':>7} | {'Números *5':>10}")
for i in range(10):
    print(f'{numeros[i]:>7} | {numeros_x5[i]:>10}')