def pesquisa_binaria(lista_de_numeros, primeiro_indice, ultimo_indice, valor_pesquisado): 
    if ultimo_indice >= primeiro_indice:
       
        indice_elemento_do_meio = (primeiro_indice + ultimo_indice) // 2
        elemento_do_meio = lista_de_numeros[indice_elemento_do_meio]
       
        if elemento_do_meio == valor_pesquisado:
            return f"{elemento_do_meio} encontrado na posição {indice_elemento_do_meio}"
 
        elif elemento_do_meio > valor_pesquisado:
            nova_posicao = indice_elemento_do_meio - 1
            return pesquisa_binaria(lista_de_numeros, primeiro_indice, nova_posicao, valor_pesquisado)
 
        elif elemento_do_meio < valor_pesquisado:
            nova_posicao = indice_elemento_do_meio + 1
            return pesquisa_binaria(lista_de_numeros, nova_posicao, ultimo_indice, valor_pesquisado)
 
    else:
        return "Não aparece na lista"
       

lista = [1, 9, 11, 21, 34, 54, 67, 90]

# Usuário digita o valor
pesquisar = int(input("Digite o número que deseja pesquisar: "))

primeiro = 0
ultimo = len(lista) - 1
 
print(pesquisa_binaria(lista, primeiro, ultimo, pesquisar))
