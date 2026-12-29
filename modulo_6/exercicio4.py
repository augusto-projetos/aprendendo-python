# Issue 33
professores = []
tempo_profissao = []

for i in range(1, 11):
    professor = input('Nome do Professor: ')
    tempo = int(input('Tempo de Profissão em minutos: '))

    professores.append(professor)
    tempo_profissao.append(tempo)

for i in range(0, 10):
    print(f'\nNome do Professor: {professores[i]}')
    print(f'Tempo de Profissão: {tempo_profissao[i]}')