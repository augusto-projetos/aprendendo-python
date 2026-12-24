# Issue 16
nome_funcionario = input('Nome do Funcionário: ')
meta = int(input('Qual é a meta de quantidade de vendas desse funcionário: '))
vendas_realidas = int(input('Quantas vendas esse funcionário fez: '))

if vendas_realidas >= meta:
    print(f'Meus Parabéns! O(a) {nome_funcionario} bateu a meta.')

else:
    print(f'Lamento. O(a) {nome_funcionario} não bateu a meta.')