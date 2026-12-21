# Chamada de funções e parâmetros
def saudacao(nome):
    print(f'Olá, {nome}!')

saudacao("João")
saudacao("Maria")
print()

# Valores de retorno
def soma(a, b):
    return a + b

resultado = soma(3, 4)
print(resultado)
print()

# Funções anônimas
quadrado = lambda x: x ** 2
print(quadrado(5))
print()

# Escopo das variáveis
def funcao():
    variavel_local = 10
    print(variavel_local)  # Acessível dentro da função


variavel_global = 20


def funcao2():
    print(variavel_global)  # Acessível de qualquer lugar


funcao()  # Imprime 10
funcao2()  # Imprime 20
print(variavel_global)  # Imprime 20
# print(variavel_local)  # Gera um erro, a variável não está definida neste escopo.
print()

# Documentação de funções
def area_retangulo(base, altura):
    """
    Calcula a área de um retângulo.


    Args:
        base (float): A base do retângulo.
        altura (float): A altura do retângulo.


    Returns:
        float: A área do retângulo.
    """
    return base * altura

# Funções com número variável de argumentos
"""
Python permite definir funções que aceitem um número variável
de argumentos. Isso é feito utilizando o operador * antes do nome
do parâmetro.
"""

def soma_variavel(*numeros):
    total = 0
    for numero in numeros:
        total += numero
    return total


print(soma_variavel(1, 2, 3))  # Imprime 6
print(soma_variavel(4, 5, 6, 7))  # Imprime 22
