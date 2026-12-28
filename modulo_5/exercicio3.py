# Issue 25
soma_total = 0.0

for i in range(1, 21):
    soma_total += (1 / i)
    resultado = 1 / i
    print(f'1/{i} = {resultado:.4f}')

print(f'\nResultado: {soma_total:.4f}')