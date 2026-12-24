# Issue 9
nome_aluno = input('Nome do Aluno: ')
nota_mat = float(input('Nota em Matemática: '))
nota_por = float(input('Nota em Português: '))
nota_geo = float(input('Nota em Geografia: '))
nota_his = float(input('Nota em História: '))

media = (nota_mat + nota_por + nota_geo + nota_his) / 4

print(f'\nNome do Aluno: {nome_aluno}')
print(f'Média final obtida: {media:.2f}')

if media >= 7:
    print('Aprovado')

else:
    print('Reprovado')