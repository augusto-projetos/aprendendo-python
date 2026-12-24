#Issue 21
data = input('Digite uma data no formato (DD/MM/AAAA): ')

partes = data.split('/') # Vai dividir a string em partes, com a / sendo o limitador
dia = int(partes[0])
mes = int(partes[1])
ano = int(partes[2])

if mes < 1 or mes > 12:
    print('\nVocê digitou o mês errado.')

else:
    bissexto = (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)

    match mes:
        case 1 | 3 | 5 | 7 | 8 | 10 | 12:
            max_dias = 31

        case 4 | 6 | 9 | 11:
            max_dias = 30

        case 2:
            max_dias = 29 if bissexto else 28

    if dia < 1 or dia > max_dias:
        print(f'\nDia inválido para o mês {mes} no ano {ano} (máximo: {max_dias} dias).')

    else:
        nomes_meses = {
            1: "janeiro", 2: "fevereiro", 3: "março", 4: "abril",
            5: "maio", 6: "junho", 7: "julho", 8: "agosto",
            9: "setembro", 10: "outubro", 11: "novembro",
            12: "dezembro"
        }

        print(f'\nData válida: {dia:02d} de {nomes_meses[mes]} de {ano}')