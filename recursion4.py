"""Dado un arreglo de enteros, diseñar e implementar algoritmos recursivos que calculen:
a. El mayor elemento de un arreglo
b. La suma de los elementos de un arreglo
c. La media de todos los elementos de un arreglo"""

def mayorLista(lst):
    ult = len(lst)-1
    return mayorL(lst, ult, lst[-1])

def mayorL (lst, pos, mayor):
    if pos == 0:
        return mayor if mayor > lst[pos] else lst[pos]
    else:
        m = mayor if mayor > lst[pos] else lst[pos]
        return mayorL(lst, pos - 1 , m)

lista=[3,8,5,9,7]

print(mayorLista(lista))