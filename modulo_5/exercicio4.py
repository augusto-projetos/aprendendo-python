# Issue 26
pares = []
print('Números Pares em ordem decrescentes:')
for i in range(100, 0, -2):
    pares.append(i)
    # Ou pode usar:
    # print(i, end=', ')

print(*pares, sep=', ') # O * desempacota da lista e o sep é para separar