# Issue 34
codigos = []
quantidades = []

for i in range(0, 4):
    cod = int(input('Código do Produto: '))
    qntd = int(input('Quantidade em Estoque: '))

    codigos.append(cod)
    quantidades.append(qntd)

print()
for j in range(0, 4):
    print(f'Código: {codigos[j]} | Quantidade em Estoque: {quantidades[j]}')