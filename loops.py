# Loop -> for
frutas = ["maçã", "banana", "laranja"]

for fruta in frutas:
    print(fruta)

print("")

# Loop -> while
contador = 0

while contador < 5:
    print(contador)
    contador += 1

print("")

# Função Break
contador = 0

while True:
    print(contador)
    contador += 1

    if contador == 5:
        break # break é utilizada para sair prematuramente de um loop, independentemente da condição

print("")

# Função Continue
for i in range(10):

    if i % 2 == 0:
        continue # A instrução continue é utilizada para pular o restante do bloco de código dentro de um loop e passar para a próxima iteração
    print(i)

print("")

#Função Pass
for i in range(5):
    pass # A instrução pass é uma operação nula que não faz nada. É utilizada como um marcador de posição quando uma instrução é sintaticamente necessária, mas nenhuma ação é desejada
