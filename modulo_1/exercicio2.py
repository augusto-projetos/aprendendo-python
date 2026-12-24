# Issue 2
nomeDisciplina = "Matemática"
descricaoDisciplina = "Capeta"
frequenciaMinima = 75
mediaMinima = 60

print(f'Nome da Disciplina: {nomeDisciplina}')
print(f'Descrição da Disciplina: {descricaoDisciplina}')
print(f'Frequência Mínima: {frequenciaMinima}')
print(f'Média Mínima: {mediaMinima}')

nomeAluno = "Luiz"
notaMat = 80
notaHist = 55
notaFis = 40
frequenciaAluno = 95

print("\nDigite o cadastro de um novo aluno: ")
nomeAluno = input('Digite o nome do aluno: ')
notaMat = float(input('Digite a nota de Matemática: '))
notaHist = float(input('Digite a nota de História: '))
notaFis = float(input('Digite a nota de Física: '))

print('\nRelatório:')
print(f'Nome do aluno: {nomeAluno}')
print(f'Nota de Matemática: {notaMat}')
print(f'Nota de História: {notaHist}')
print(f'Nota de Física: {notaFis}')