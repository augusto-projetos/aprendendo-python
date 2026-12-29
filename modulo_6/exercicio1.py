# Issue 30
matriculas = []

while len(matriculas) < 10:
    matricula = int(input('Número de Matrícula: '))

    if matricula in matriculas:
        print('Esse número de matrícula já existe. Digite novamente.')
    else:
        matriculas.append(matricula)

print(*matriculas, sep=', ')