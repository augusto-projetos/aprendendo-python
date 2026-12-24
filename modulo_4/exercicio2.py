# Issue 19
print('===== Cardápio Super Dogão =====')
print('Opção | Promoção            | Especificação                                       | Preço (R$)')
print('------+---------------------+-----------------------------------------------------+-----------')
print('1     | Big Super Sanduba   | 2 hambúrgueres, queijo, batata frita e refrigerante | R$5,00')
print('2     | Quase Super Sanduba | 1 hambúrguer, batata frita e refrigerante           | R$3,00')
print('3     | Mirradus Sanduba    | 1 misto quente e refrigerante                       | R$1,50')

opcao = int(input('\nDigite qual opção do cardápio você vai querer: '))

while opcao not in [1, 2, 3]:
    opcao = int(input('Opção incorreta. Digite uma opção válida: '))

print()
match opcao:
    case 1:
        print('Você escolheu o Big Super Sanduba, valor R$5,00')

    case 2:
        print('Você escolheu o Quase Super Sanduba, valor R$3,00')

    case 3:
        print('Você escolheu o Mirradus Sanduba, valor R$1,50')

print('Volte sempre!')