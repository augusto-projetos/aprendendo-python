# Issue 41
linhasA, colunasA = 5, 6
linhasB, colunasB = 6, 5

matrizA = [[0.0 for _ in range(colunasA)] for _ in range(linhasA)]
matrizB = [[0.0 for _ in range(colunasB)] for _ in range(linhasB)]

for i in range(linhasA):
    for j in range(colunasA):

        num = float(input('Digite um número: '))

        matrizA[i][j] = num
        matrizB[j][i] = num

print('\nMatriz A:')
for linha in matrizA:
    print(' '.join(f"{x}" for x in linha))

print('\nMatriz B (transposta):')
for linha in matrizB:
    print(' '.join(f"{x}" for x in linha))