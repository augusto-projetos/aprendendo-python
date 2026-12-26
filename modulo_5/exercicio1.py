# Issue 23
qntd_pecas = 1
pecas_aprovadas = 0
pecas_reprovadas = 0
numero_pecas = {}

while qntd_pecas <= 4:
    numero_peca = int(input('Número de Código da Peça: '))
    decisao = input('A peça está aprovada (A) ou reprovada (R): ').strip().lower()

    while decisao != 'a' and decisao != 'r':
        decisao = input('Digite a opção correta: ').strip().lower()

    if decisao == 'a':
        print('Você aprovou a peça.\n')
        pecas_aprovadas += 1
        numero_pecas.update({numero_peca: "aprovada"})

    elif decisao == 'r':
        print('Você reprovou a peça.\n')
        pecas_reprovadas += 1
        numero_pecas.update({numero_peca: "reprovada"})

    qntd_pecas += 1

print('\nPeças Aprovadas:')
for peca_id, status in numero_pecas.items():
    if status == 'aprovada':
        print(f'{peca_id}: {status}')

print('\nPeças Reprovadas:')
for peca_id, status in numero_pecas.items():
    if status == 'reprovada':
        print(f'{peca_id}: {status}')

print(f'\nTotal de Peças Aprovadas: {pecas_aprovadas}')
print(f'Total de Peças Reprovadas: {pecas_reprovadas}')