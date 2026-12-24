# Issue 20
nome_funcionario = input('Nome do Funcionário: ')
qntd_vendas = int(input(f'Quantidade de produtos vendidos do {nome_funcionario}: '))

if qntd_vendas <= 250:
    comissao = qntd_vendas * 1

elif qntd_vendas > 250 and qntd_vendas <= 500:
    comissao = qntd_vendas * 1.50

else:
    comissao = qntd_vendas * 2

print(f'\nNome do Funcionário: {nome_funcionario}')
print(f'Total a receber: R${comissao:.2f}')