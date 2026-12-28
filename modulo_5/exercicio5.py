# Issue 27
total_pessoas = 15
total_f = 0
total_m = 0
altura_total = 0
altura_total_f = 0
altura_max = float("-inf")
altura_min = float("inf")

for i in range(1, total_pessoas + 1):

    altura = float(input(f'{i} - Altura da pessoa: '))

    altura_total += altura

    if altura > altura_max:
        altura_max = altura

    if altura < altura_min:
        altura_min = altura

    print('0 - Masculino\n'
          '1 - Feminino')
    sexo = int(input('Qual o sexo (0) ou (1): '))

    while sexo not in (0, 1):
        sexo = int(input('Digite a opção correta: '))

    if sexo == 1:
        total_f += 1
        altura_total_f += altura
    else:
        total_m += 1

    print()

print(f'Maior altura registrada: {altura_max:.2f}')
print(f'Menor altura registrada: {altura_min:.2f}')

if total_f != 0:
    altura_media_f = altura_total_f / total_f
    print(f'Média de altura feminina registrada: {altura_media_f:.2f}')
else:
    print('Nenhuma mulher foi registrada.')

altura_media = altura_total / total_pessoas
porcentagem_m = (total_m * 100) / total_pessoas

print(f'Média geral de altura registrada: {altura_media:.2f}')
print(f'Percentual de homens registrados: {porcentagem_m:.2f}%')