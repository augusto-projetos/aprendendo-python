#Escrita de Arquivo
arquivo = open("dados.txt", "w")
arquivo.write("Olá, mundo!")
arquivo.close()

# Leitura de Arquivo
arquivo = open("dados.txt", "r")
conteudo = arquivo.read()
print(conteudo)
arquivo.close()
