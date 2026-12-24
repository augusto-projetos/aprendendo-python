# Issue 6
nomeCliente = input('Digite seu nome: ')

# Preço do cardápio
hot_dog = 1.00
hamburguer = 1.30
cheeseburguer = 1.50                                                                                
refrigerante_em_lata = 1.00                                                                         
batatas_fritas = 0.80

total = 0.0
escolha = -1
pedidos = []

while escolha != 0:
    
    print('\n===== Cardápio da Lanchonete Super Dogão =====')
    print(f'1 - Hot Dog: R${hot_dog}')
    print(f'2 - Hambúrguer: R${hamburguer}')
    print(f'3 - Cheeseburguer: R${cheeseburguer}')
    print(f'4 - Refrigerante em Lata: R${refrigerante_em_lata}')
    print(f'5 - Batatas Fritas: R${batatas_fritas}')
    print(f'0 - Sair e finalizar o pedido')

    print('\nEscolha quantos pedidos você quiser')
    escolha = int(input('Digite uma das opções: '))

    while escolha not in [0, 1, 2, 3, 4, 5]:
        escolha = int(input('Escolha uma das opções disponíveis: '))

    match escolha:
        case 1:
            total += hot_dog
            pedidos.append("Hot Dog")
            print('\nHot Dog adicionado ao pedido')
        case 2:
            total += hamburguer
            pedidos.append("Hambúrguer")
            print('\nHambúrguer adicionado ao pedido')
        case 3:
            total += cheeseburguer
            pedidos.append("Cheeseburguer")
            print('\nCheeseburguer adicionado ao pedido')
        case 4:
            total += refrigerante_em_lata
            pedidos.append("Refrigerante em Lata")
            print('\nRefrigerante em Lata adicionado ao pedido')
        case 5:
            total += batatas_fritas
            pedidos.append("Batatas Fritas")
            print('\nBatatas Fritas adicionado ao pedido')

print('\n===== Resumo do Pedido =====')
print(f'Cliente: {nomeCliente}')

if not pedidos:
    print('Nenhum item foi adicionado.')

else:
    print('Itens:')
    for item in pedidos:
        print(f' - {item}')

total_formatado = f'{total:.2f}'.replace('.', ',')
print(f'Total do Pedido: R${total_formatado}')
print('=============================')