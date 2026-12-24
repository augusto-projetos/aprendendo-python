# Issue 22
contribuintes = {}

while True:
    nome = input('Nome do Contribuinte (ou digite "fim" para encerar): ').strip()
    if nome.lower() == "fim":
        break

    cpf = input('CPF: ').strip()
    renda_anual = float(input('Renda Anual: '))
    dependentes = int(input('Número de Dependentes: '))

    desconto_dependente = 110.0
    renda_liquida = max(0.0, renda_anual - (dependentes * desconto_dependente))

    if renda_liquida <= 900:
        aliquota = 0 # Isento

    elif renda_liquida <= 5000:
        aliquota = 0.05 # 5%

    elif renda_liquida <= 10000:
        aliquota = 0.10 # 10%

    else:
        aliquota = 0.15 # 15%

    imposto = renda_liquida * aliquota
    contribuintes[nome] = imposto

print()
for nome, imposto in contribuintes.items():
    print(f'Nome: {nome}. Total de Imposto: R${imposto:.2f}')