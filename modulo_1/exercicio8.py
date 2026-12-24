# Issue 8
nomeProduto = input('Nome do Produto: ')
custoFabricacao = float(input('Preço de Fabricação: R$'))
taxaImposto = float(input('Porcentagem da Taxa de Imposto: '))
taxaDistribuidora = float(input('Porcentagem da Taxa da Distribuidora: '))

valorTaxa = (taxaImposto + taxaDistribuidora) / 100
precoFinal = custoFabricacao + (custoFabricacao * valorTaxa)

print(f'\nNome do Produto: {nomeProduto}')
print(f'Valor Final do Produto: R${precoFinal}')