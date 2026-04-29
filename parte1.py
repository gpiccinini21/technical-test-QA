def eliminar_duplicados(lista):
    #Lista vacia que se retorna al final
    lista_sin_duplicados = []
    #Se recorre toda la lista por cada numero
    for numero in lista:
        #Si el numero no esta en la lista sin duplicados, se agrega a la lista sin duplicados
        if numero not in lista_sin_duplicados:
            lista_sin_duplicados.append(numero)
    #Se devuelve la lista sin duplicados
    return lista_sin_duplicados

def menor_a_mayor(lista):
    #Se copia la lista para no modificar la original
    lista_ordenada = lista[:]
    #Se revisa cada numero con el siguiente
    for i in range(len(lista_ordenada)):
        for j in range(i + 1, len(lista_ordenada)):
            #Si el numero siguiente es menor que el numero actual, se intercambian de posicion
            if lista_ordenada[j] < lista_ordenada[i]:
                lista_ordenada[i], lista_ordenada[j] = lista_ordenada[j], lista_ordenada[i]
    #Se devuelve la lista ordenada de menor a mayor
    return lista_ordenada

lista = [1,2,3,4,5,6,7,8,9,10,11,1,4,5,8,3,13,24,54,6,7,88,12,15,65,44,32,2,8,9]
print("Lista original:", lista)

lista_nueva = eliminar_duplicados(lista)
print("Lista sin duplicados:", lista_nueva)
print("Lista ordenada de menor a mayor:", menor_a_mayor(lista_nueva))
