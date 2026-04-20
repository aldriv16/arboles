from graphviz import Digraph

# Nodo del árbol
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

# Función para construir árbol
def construir_arbol(expresion):
    pila_nodos = []
    pila_operadores = []

    def aplicar_operador():
        operador = pila_operadores.pop()
        derecho = pila_nodos.pop()
        izquierdo = pila_nodos.pop()
        nodo = Nodo(operador)
        nodo.izquierda = izquierdo
        nodo.derecha = derecho
        pila_nodos.append(nodo)

    prioridad = {'+':1,'-':1,'*':2,'/':2}

    i = 0
    while i < len(expresion):
        if expresion[i] == " ":
            i += 1
            continue

        if expresion[i].isdigit():
            numero = ""
            while i < len(expresion) and expresion[i].isdigit():
                numero += expresion[i]
                i += 1
            pila_nodos.append(Nodo(numero))
            continue

        elif expresion[i] == "(":
            pila_operadores.append(expresion[i])

        elif expresion[i] == ")":
            while pila_operadores[-1] != "(":
                aplicar_operador()
            pila_operadores.pop()

        else:
            while (pila_operadores and pila_operadores[-1] != "(" and
                   prioridad[pila_operadores[-1]] >= prioridad[expresion[i]]):
                aplicar_operador()
            pila_operadores.append(expresion[i])

        i += 1

    while pila_operadores:
        aplicar_operador()

    return pila_nodos[-1]

# Dibujar árbol
def graficar(arbol):
    dot = Digraph()

    def agregar_nodos(nodo):
        if nodo:
            dot.node(str(id(nodo)), nodo.valor)
            if nodo.izquierda:
                dot.edge(str(id(nodo)), str(id(nodo.izquierda)))
                agregar_nodos(nodo.izquierda)
            if nodo.derecha:
                dot.edge(str(id(nodo)), str(id(nodo.derecha)))
                agregar_nodos(nodo.derecha)

    agregar_nodos(arbol)
    dot.render("arbol_expresion", view=True)

# Expresión
expresion = "3*(9-3*4)"

arbol = construir_arbol(expresion)
graficar(arbol)