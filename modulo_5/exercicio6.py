# Issue 28
import math

while True:
    try:
        num = int(input('Digite um número inteiro: '))
        break

    except ValueError:
        print('Valor inválido. Digite um número INTEIRO.')

eh_primo = num > 1

if eh_primo:
    for divisor in range(2, math.isqrt(num) + 1):
        if num % divisor == 0:
            eh_primo = False
            break

if eh_primo:
    print(f'O número {num} é primo.')

else:
    print(f'O número {num} não é primo.')