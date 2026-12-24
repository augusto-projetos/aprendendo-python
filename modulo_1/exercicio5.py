# Issue 5
# Leitura dos dados da conta
nomeCorrentista = input('Digite o nome do correntista: ')
nomeBanco = input('Digite o nome do banco: ')
numeroConta = int(input('Digite o número da conta: '))
limiteCredito = float(input('Digite o limite de crédito aprovado: R$'))
saldoAtual = float(input('Digite seu saldo atual: R$'))

# Leitura das movimentações
chequesDebitar = float(input('\nDigite o valor total dos cheques que tem para debitar: R$'))
dinheiroCreditar = float(input('Digite o valor total do dinheiro que tem para creditar: R$'))
chequesCreditar = float(input('Digite o valor total dos cheques que tem para creditar: R$'))

# Cálculo do Saldo Disponível
saldoDisponivel = (limiteCredito + chequesCreditar + dinheiroCreditar) - chequesDebitar

# Extrato
print(f'\nNome do Proprietário: {nomeCorrentista}')
print(f'Nome do Banco: {nomeBanco}')
print(f'Número da Conta: {numeroConta}')
print(f'Saldo Disponível Calculado: R${saldoDisponivel:.2f}')