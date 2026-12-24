# Issue 4
nomeLoja = input('Digite o nome da loja: ')
vendasJaneiro = float(input('Digite total de vendas que foram feitos em Janeiro: '))
vendasFevereiro = float(input('Digite total de vendas que foram feitos em Fevereiro: '))
vendasMarco = float(input('Digite total de vendas que foram feitos em Março: '))
vendasAbril = float(input('Digite total de vendas que foram feitos em Abril: '))
vendasMaio = float(input('Digite total de vendas que foram feitos em Maio: '))
vendasJunho = float(input('Digite total de vendas que foram feitos em Junho: '))
vendasJulho = float(input('Digite total de vendas que foram feitos em Julho: '))
vendasAgosto = float(input('Digite total de vendas que foram feitos em Agosto: '))
vendasSetembro = float(input('Digite total de vendas que foram feitos em Setembro: '))
vendasOutubro = float(input('Digite total de vendas que foram feitos em Outubro: '))
vendasNovembro = float(input('Digite total de vendas que foram feitos em Novembro: '))
vendasDezembro = float(input('Digite total de vendas que foram feitos em Dezembro: '))

totalSemestre1 = vendasJaneiro + vendasFevereiro + vendasMarco + vendasAbril + vendasMaio + vendasJunho
totalSemestre2 = vendasJulho + vendasAgosto + vendasSetembro + vendasOutubro + vendasNovembro + vendasDezembro

print(f'\nNome da Loja: {nomeLoja}')
print(f'Total do Primeiro Semestre: {totalSemestre1}')
print(f'Total do Segundo Semestre: {totalSemestre2}')