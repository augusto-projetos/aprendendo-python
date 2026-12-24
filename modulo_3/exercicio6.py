# Issue 17
print('Você receberá duas perguntas, na primeira, você deve escrever exatamente "Maria"'
      '\nNa segunda, você deve digitar exatamente "5000"'
      '\nCaso algumas das condições não sejam atendidas, o programa vai falhar.\n')

nome = input('Digite o nome correspondente: ')
valor = int(input('Digite o valor correspondente: '))

if nome == "Maria" and valor == 5000:
    valor += 3000
    print(f'Você digitou corretamente, por isso foram somados 3000 no valor anterior.'
          f'\nTotalizando: {valor}')

else:
    print('Você digitou errado algum parâmetro, então deu erro.')