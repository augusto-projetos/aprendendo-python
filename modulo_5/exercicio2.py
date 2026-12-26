# Issue 24
qntd_candidatos = 0
idade_total = 0
qntd_candidatos_f = 0
qntd_candidatos_m = 0
elegiveis = []

while True:

    while True:
        try:
            numero_candidato = int(input('Número do Candidato (ou digite 0 para encerrar): '))
            break
        except ValueError:
            print('Digite apenas números inteiros.')

    if numero_candidato == 0:
        break

    while True:
        try:
            idade_candidato = int(input('Idade do Candidato: '))
            if idade_candidato > 0:
                break
            print('A idade deve ser maior que zero.')

        except ValueError:
            print('Digite apenas números inteiros.')

    qntd_candidatos += 1
    idade_total += idade_candidato
    
    print('M - Masculino'
          '\nF - Feminino')
    sexo_candidato = input('Digite M ou F: ').strip().lower()

    while sexo_candidato not in ('m', 'f'):
        sexo_candidato = input('Opção inválida, digite a opção correta: ').strip().lower()

    if sexo_candidato == 'm':
        qntd_candidatos_m += 1
    else:
        qntd_candidatos_f += 1

    experiencia = input('Tem experiência? (S) Sim ou (N) Não: ').strip().lower()

    while True:
        match experiencia:
            case 's' | 'sim' | 'n' | 'não' | 'nao':
                break
            case _:
                print('\nEscolha a opção correta.')
                experiencia = input('Tem experiência? (S) Sim ou (N) Não: ').strip().lower()

    tem_experiencia = experiencia in ('s', 'sim')
    if idade_candidato >= 18 and tem_experiencia:
        elegiveis.append({
            'numero': numero_candidato,
            'sexo': sexo_candidato.upper(),
            'idade': idade_candidato,
            'experiencia': 'Sim'
        })

    print()

if qntd_candidatos == 0:
    print('Nenhum Candidato foi cadastrado.')

else:
    idade_media = idade_total / qntd_candidatos
    print(f'Idade Média dos Candidatos: {idade_media:.1f}')
    print(f'Total de Candidatos Masculinos: {qntd_candidatos_m}')
    print(f'Total de Candidatas Femininas: {qntd_candidatos_f}')

    print('\nCandidatos elegíveis (18+ anos e com experiência): ')
    if not elegiveis:
        print('Nenhum candidato atendeu aos requisitos.')

    else:
        for i in elegiveis:
            print(
                f"- N° {i['numero']} | Sexo: {i['sexo']} | "
                f"Idade: {i['idade']} | Experiência: {i['experiencia']}"
            )
