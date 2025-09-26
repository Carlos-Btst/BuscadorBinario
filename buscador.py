def rec_btree(lista, alvo, contador = 0):
    fim = len(lista) - 1
    comeco = 0
    if comeco <= fim:
        contador += 1
        meio = (comeco + fim + 1) // 2
        if lista[meio] == alvo:
            return contador
        elif lista[meio] < alvo:
            comeco = meio + 1
        else:
            fim = meio - 1
        return rec_btree(lista[comeco:fim + 1], alvo, contador)
    else:
        return contador

entrada = input()
entrada = [int(x) for x in entrada.split()]
alvo = entrada.pop(0)
print(rec_btree(entrada, alvo))