from collections import deque


class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None


def insertar(nodo, valor):
    if nodo is None:
        return Nodo(valor)
    if valor < nodo.valor:
        nodo.izquierdo = insertar(nodo.izquierdo, valor)
    elif valor > nodo.valor:
        nodo.derecho = insertar(nodo.derecho, valor)
    return nodo


# Código 1: Preorden
def preorden(nodo):
    if nodo is not None:
        print(nodo.valor, end=" ")
        preorden(nodo.izquierdo)
        preorden(nodo.derecho)


# Código 2: Inorden
def inorden(nodo):
    if nodo is not None:
        inorden(nodo.izquierdo)
        print(nodo.valor, end=" ")
        inorden(nodo.derecho)


# Código 3: Postorden
def postorden(nodo):
    if nodo is not None:
        postorden(nodo.izquierdo)
        postorden(nodo.derecho)
        print(nodo.valor, end=" ")


# Código 4: Recorrido por niveles
def por_niveles(raiz):
    if raiz is None:
        return

    cola = deque()
    cola.append(raiz)

    while cola:
        nodo = cola.popleft()
        print(nodo.valor, end=" ")

        if nodo.izquierdo is not None:
            cola.append(nodo.izquierdo)

        if nodo.derecho is not None:
            cola.append(nodo.derecho)


raiz = None
for valor in [50, 30, 70, 20, 40, 60, 80]:
    raiz = insertar(raiz, valor)

print("Preorden:")
preorden(raiz)

print("\nInorden:")
inorden(raiz)

print("\nPostorden:")
postorden(raiz)

print("\nPor niveles:")
por_niveles(raiz)
print()
