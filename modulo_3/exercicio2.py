# Issue 13
nome_pessoa1 = input('Nome da Primeira Pessoa: ')
ano_nascimento1 = int(input('Ano de Nascimento da Primeira Pessoa: '))
nome_pessoa2 = input('Nome da Segunda Pessoa: ')
ano_nascimento2 = int(input('Ano de Nascimento da Segunda Pessoa: '))

idade_atual1 = 2026 - ano_nascimento1
idade_atual2 = 2026 - ano_nascimento2

print(f'\nNome: {nome_pessoa1}')
print(f'Idade: {idade_atual1}')

print(f'\nNome: {nome_pessoa2}')
print(f'Idade: {idade_atual2}')

if idade_atual1 == idade_atual2:
    print(f'{nome_pessoa1} e {nome_pessoa2} possuem a mesma idade.')

elif idade_atual1 > idade_atual2:
    print(f'{nome_pessoa1} é mais velho(a) do que {nome_pessoa2}')

else:
    print(f'{nome_pessoa2} é mais velho(a) do que {nome_pessoa1}')