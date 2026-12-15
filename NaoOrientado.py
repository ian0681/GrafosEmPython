# Esse Grafo não funciona com arestas duplas

n = int(input("Digite o número de vértices: "))

matriz = []
for i in range(n):
    matriz.append([0]*n)

lista = []
for i in range(n):
    lista.append([])

arestas_cadastradas = set()
quantidade = int(input("Digite o número de arestas: "))
contador = 0

while contador < quantidade:
    print("\nAresta", contador + 1)
    origem = int(input("Vértice de origem: "))
    destino = int(input("Vértice de destino: "))

    if origem < 1 or origem > n or destino < 1 or destino > n:
        print("ERRO: vértice inválido!")
        print("Digite vértices entre 1 e", n)
        continue

    if origem == destino:
        print("ERRO: Não é permitido o vértice se ligar a si mesmo!")
        continue

    if origem < destino:
        aresta = (origem, destino)
    else:
        aresta = (destino, origem)

    if aresta in arestas_cadastradas:
        print("ERRO: Esta aresta já existe!")
        continue

    arestas_cadastradas.add(aresta)

    matriz[origem-1][destino-1] = 1
    matriz[destino-1][origem-1] = 1

    lista[origem-1].append(destino)
    lista[destino-1].append(origem)

    contador += 1

print("\nMATRIZ DE ADJACÊNCIA")
for linha in matriz:
    print(linha)

for i in range(n):
    print(i+1, "-->", lista[i])