# Issue 36
nomes = []

for _ in range(5):
    nome = input('Digite um nome: ')

    nomes.append(nome)

print('\nOrdem digitada:')
for i in range(5):
    print(f'{i+1} -', nomes[i])

print('\nOrdem inversa:')
for i in range(4, 0-1, -1):
    print(f'{i+1} -', nomes[i])