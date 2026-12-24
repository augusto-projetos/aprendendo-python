# Issue 7
cotacao_dolar = float(input('Quanto está a Cotação do Dólar para o Real: '))
valor_reais = float(input('Digite um valor em Reais para transformar em Dólares: R$'))
valor_dolares = float(input('Digite um valor em Dólares para transformar em Reais: $'))

conversao_para_reais = valor_dolares * cotacao_dolar
conversao_para_dolares = valor_reais / cotacao_dolar

print(f'\nReais convertidos para Dólares: ${conversao_para_dolares:.2f}')
print(f'Dólares convertidos para Reais: ${conversao_para_reais:.2f}')