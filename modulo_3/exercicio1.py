# Issue 12
num1 = float(input('Digite um número aleatório: '))
num2 = float(input('Digite outro número aleatório: '))

if num1 == num2:
    print('\nOs dois números informados são iguais.')

elif num1 > num2:
    print(f'\n{num1} é maior que {num2}')

else:
    print(f'\n{num2} é maior que {num1}')