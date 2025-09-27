import random
import math

# Função para calcular a distância euclidiana entre dois pontos
def distancia(ponto1, ponto2):
    soma = 0
    for i in range(len(ponto1)):
        soma += (ponto1[i] - ponto2[i]) ** 2
    return math.sqrt(soma)

# Função principal do algoritmo K-means
def kmeans(dados, k, max_iter=100):
    # Inicializa os centróides aleatoriamente a partir dos dados
    centroides = random.sample(dados, k)

    for _ in range(max_iter):
        # Etapa 1: Atribuir cada ponto ao centróide mais próximo
        grupos = [[] for _ in range(k)]
        for ponto in dados:
            distancias = [distancia(ponto, c) for c in centroides]
            indice_centroide_proximo = distancias.index(min(distancias))
            grupos[indice_centroide_proximo].append(ponto)

        # Etapa 2: Atualizar os centróides (média dos pontos em cada grupo)
        novos_centroides = []
        for grupo in grupos:
            if grupo:  # evita divisão por zero
                media = [sum(dim) / len(grupo) for dim in zip(*grupo)]
                novos_centroides.append(media)
            else:
                # se grupo vazio, mantém o centróide antigo
                novos_centroides.append(random.choice(dados))

        # Convergência: se os centróides não mudarem, para
        if novos_centroides == centroides:
            break
        centroides = novos_centroides

    return grupos, centroides

# ====================== Exemplo ======================

# Conjunto de dados 2D (pontos)
dados = [
    [1, 2], [2, 1], [3, 2],
    [8, 9], [9, 8], [10, 10],
    [5, 4], [6, 5], [5, 6]
]

# Número de clusters
k = 3

# Executa K-means
grupos, centroides = kmeans(dados, k)

# Resultado
for i, grupo in enumerate(grupos):
    print(f"\nGrupo {i+1}: {grupo}")
print("\nCentroides finais:", centroides)
