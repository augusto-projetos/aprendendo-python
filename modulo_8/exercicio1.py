# Issue 40
linhas, colunas = 11, 3
total_alunos = 10
total_media_final = 0
total_frequencia = 0

# Cria uma matriz 11x3 preenchida com 0
matriz = [[0 for _ in range(colunas)] for _ in range(linhas)]

for i in range(total_alunos):

    while True:
        try:
            matricula = int(input('Número da Matrícula: '))
            media_final = float(input('Média Final do Aluno: '))
            frequencia = float(input('Porcentagem de Frequência (%): '))
            break
        except ValueError:
            print('\nVocê digitou errado, tente novamente.\n')

    matriz[i][0] = matricula
    matriz[i][1] = media_final
    matriz[i][2] = frequencia

    total_media_final += media_final
    total_frequencia += frequencia
    print()

media_geral_medias_finais = total_media_final / total_alunos
media_geral_frequencias = total_frequencia / total_alunos

matriz[10][0] = total_alunos
matriz[10][1] = media_geral_medias_finais
matriz[10][2] = media_geral_frequencias

print(f"{'Número de Matrícula':>19} | {'Média Final':>11} | {'Frequência (%)':>14}")
for i in range(linhas):
    print(f"{matriz[i][0]:>19} | {matriz[i][1]:>11} | {matriz[i][2]:>14}")