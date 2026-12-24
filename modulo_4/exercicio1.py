# Issue 18
nome_aluno = input('Nome do Aluno: ')
nota_mat = float(input('Nota de Matemática: '))
nota_port = float(input('Nota de Português: '))
nota_log = float(input('Nota de Lógica: '))
print()

media_notas = (nota_mat + nota_port + nota_log) / 3

if media_notas >= 6:
    print(f'O aluno {nome_aluno} passou com {media_notas:.2f} pontos.')

else:
    print(f'O aluno {nome_aluno} não passou, pois ficou com {media_notas:.2f} pontos.')

notas = [
    (nota_mat, 'Matemática'),
    (nota_port, 'Português'),
    (nota_log, 'Lógica')
]
notas.sort(reverse=True)

print('\nColocando em ordem decrescente as notas:')
for nota, disciplina in notas:
    print(f'{disciplina}: {nota:.2f}')