# Issue 11
nome_cliente = input('Nome do Cliente: ')
nome_produto = input('Nome do Produto: ')
preco_original = float(input('Preço original do produto: R$'))

valor_desconto = preco_original * 0.35
preco_com_desconto = preco_original - valor_desconto

print(f'\nNome do Cliente: {nome_cliente}')
print(f'Preço Original do Produto: R${preco_original}')
print(f'Valor do Desconto (35%): R${valor_desconto}')
print(f'Preço Final com Desconto: R${preco_com_desconto}')