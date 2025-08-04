import json
import yaml
import xml.etree.ElementTree as ET
from collections import defaultdict

# ===============================
# 1. FUNCIONES PARA AFD
# ===============================
def transicion(estado_actual, simbolo, delta):
    return delta.get((estado_actual, simbolo))

def estado_final(q0, w, delta):
    estado_actual = q0
    for simbolo in w:
        estado_actual = transicion(estado_actual, simbolo, delta)
        if estado_actual is None:
            break
    return estado_actual

def derivacion(q0, w, delta):
    estado_actual = q0
    camino = [estado_actual]
    for simbolo in w:
        estado_actual = transicion(estado_actual, simbolo, delta)
        if estado_actual is None:
            break
        camino.append(estado_actual)
    return camino

def aceptado(q0, w, F, delta):
    return estado_final(q0, w, delta) in F

# ===============================
# 2. CONVERSIÓN ε-AFN A AFD
# ===============================
def epsilon_clausura(estado, delta):
    stack = [estado]
    visitados = {estado}
    while stack:
        actual = stack.pop()
        for (q, simbolo, destino) in delta:
            if q == actual and simbolo == 'ε' and destino not in visitados:
                visitados.add(destino)
                stack.append(destino)
    return visitados

def epsilon_clausura_conjunto(estados, delta):
    clausura = set()
    for e in estados:
        clausura |= epsilon_clausura(e, delta)
    return clausura

def mover(estados, simbolo, delta):
    destinos = set()
    for estado in estados:
        for (q, char, q_next) in delta:
            if q == estado and char == simbolo:
                destinos.add(q_next)
    return destinos

def convertir_epsilon_afn_a_afd(Q, Σ, q0, F, delta):
    estado_inicial = frozenset(epsilon_clausura(q0, delta))
    no_marcados = [estado_inicial]
    estados_afd = [estado_inicial]
    delta_afd = {}
    finales_afd = set()

    while no_marcados:
        T = no_marcados.pop()
        for simbolo in Σ:
            if simbolo == 'ε':
                continue
            U = epsilon_clausura_conjunto(mover(T, simbolo, delta), delta)
            if not U:
                continue
            if frozenset(U) not in estados_afd:
                estados_afd.append(frozenset(U))
                no_marcados.append(frozenset(U))
            delta_afd[(frozenset(T), simbolo)] = frozenset(U)

    for estado in estados_afd:
        if any(f in estado for f in F):
            finales_afd.add(estado)

    return estados_afd, Σ, estado_inicial, finales_afd, delta_afd

# ===============================
# 3. AFN PARA LENGUAJES
# ===============================
def construir_afn_penultima_uno():
    Q = ["q0", "q1", "q2"]
    Σ = ["0", "1"]
    q0 = "q0"
    F = ["q2"]
    δ = [
        ("q0", "0", "q0"), ("q0", "1", "q0"),
        ("q0", "1", "q1"),
        ("q1", "0", "q2"), ("q1", "1", "q2"),
    ]
    return Q, Σ, q0, F, δ

def construir_afn_dos_consecutivos():
    Q = ["q0", "q1", "q2"]
    Σ = ["0", "1"]
    q0 = "q0"
    F = ["q2"]
    δ = [
        ("q0", "0", "q1"), ("q0", "1", "q1"),
        ("q1", "0", "q2"), ("q1", "1", "q2"),
        ("q2", "0", "q2"), ("q2", "1", "q2"),
    ]
    return Q, Σ, q0, F, δ

def construir_afn_diferencia_mod5():
    Q = [f"q{i}" for i in range(5)]
    Σ = ["0", "1"]
    q0 = "q0"
    F = ["q0"]
    δ = []
    for i in range(5):
        δ.append((f"q{i}", "0", f"q{(i+1)%5}"))
        δ.append((f"q{i}", "1", f"q{(i-1)%5}"))
    return Q, Σ, q0, F, δ

# ===============================
# 4. ÁRBOLES SINTÁCTICOS DE REGEX
# ===============================
class Nodo:
    def __init__(self, valor, izq=None, der=None):
        self.valor = valor
        self.izq = izq
        self.der = der

def construir_arbol_regex(expr):
    operadores = []
    operandos = []

    def aplicar_operador():
        op = operadores.pop()
        if op == '*':
            nodo = Nodo(op, operandos.pop())
        else:
            der = operandos.pop()
            izq = operandos.pop()
            nodo = Nodo(op, izq, der)
        operandos.append(nodo)

    for c in expr:
        if c.isalnum() or c == 'ε':
            operandos.append(Nodo(c))
        elif c in ['|', '.']:
            while operadores and operadores[-1] in ['|', '.']:
                aplicar_operador()
            operadores.append(c)
        elif c == '*':
            operandos.append(Nodo('*', operandos.pop()))
        elif c == '(':
            operadores.append(c)
        elif c == ')':
            while operadores[-1] != '(':
                aplicar_operador()
            operadores.pop()

    while operadores:
        aplicar_operador()

    return operandos[-1]

def a_prefijo(nodo):
    if not nodo:
        return ""
    if not nodo.izq and not nodo.der:
        return nodo.valor
    if nodo.valor == '*':
        return f"*{a_prefijo(nodo.izq)}"
    return f"{nodo.valor}{a_prefijo(nodo.izq)}{a_prefijo(nodo.der)}"

def a_postfijo(nodo):
    if not nodo:
        return ""
    if not nodo.izq and not nodo.der:
        return nodo.valor
    if nodo.valor == '*':
        return f"{a_postfijo(nodo.izq)}*"
    return f"{a_postfijo(nodo.izq)}{a_postfijo(nodo.der)}{nodo.valor}"

# ===============================
# 5. PRUEBAS
# ===============================
if __name__ == "__main__":
    print("\n=== 1. AFD ===")
    automata_afd = {
        "Q": ["q0", "q1", "q2"],
        "Σ": ["a", "b"],
        "q0": "q0",
        "F": ["q2"],
        "δ": [
            ("q0", "a", "q1"),
            ("q1", "a", "q1"),
            ("q1", "b", "q2"),
            ("q2", "a", "q2"),
            ("q2", "b", "q2"),
        ]
    }
    delta_dic = {(q, s): q_next for q, s, q_next in automata_afd["δ"]}
    w = "aabbaa"
    print(f"Cadena: {w}")
    print("Estado final:", estado_final(automata_afd["q0"], w, delta_dic))
    print("Derivación:", " -> ".join(derivacion(automata_afd["q0"], w, delta_dic)))
    print("Aceptado:", aceptado(automata_afd["q0"], w, automata_afd["F"], delta_dic))

    print("\n=== 2. ε-AFN -> AFD ===")
    automata_epsilon = {
        "Q": ["q0", "q1", "q2", "q3"],
        "Σ": ["+", "-", ".", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "ε"],
        "q0": "q0",
        "F": ["q3"],
        "δ": [
            ("q0", "ε", "q1"),
            ("q1", "+", "q1"), ("q1", "-", "q1"),
            *[( "q1", str(d), "q1") for d in range(10)],
            ("q1", ".", "q2"),
            *[( "q2", str(d), "q3") for d in range(10)],
            *[( "q3", str(d), "q3") for d in range(10)],
        ]
    }

    estados, sigma, q0_afd, finales, delta_afd = convertir_epsilon_afn_a_afd(
        automata_epsilon["Q"],
        automata_epsilon["Σ"],
        automata_epsilon["q0"],
        automata_epsilon["F"],
        automata_epsilon["δ"]
    )
    print("Estados AFD:", [set(e) for e in estados])
    print("Estado inicial:", set(q0_afd))
    print("Estados finales:", [set(f) for f in finales])
    print("Transiciones:")
    transiciones_por_estado = defaultdict(list)
    for (k, s), v in delta_afd.items():
        transiciones_por_estado[k].append((s, v))

    for estado, transiciones in transiciones_por_estado.items():
        print(f"{set(estado)}:")
        for simbolo, destino in transiciones:
            print(f"  -- {simbolo} --> {set(destino)}")

    print("\nDerivación de cadenas (ε-AFN convertido):")
    cadenas = ["+0.1234567", "9273.", "2025.333"]
    for cadena in cadenas:
        camino = [q0_afd]
        estado_actual = q0_afd
        for simbolo in cadena:
            estado_actual = delta_afd.get((estado_actual, simbolo))
            if estado_actual is None:
                break
            camino.append(estado_actual)
        print(f"\nCadena: {cadena}")
        print("Derivación:", " -> ".join([str(set(e)) for e in camino]))
        print("Aceptada:", any(f in estado_actual for f in finales) if estado_actual else False)

    print("\n=== 3. AFN -> AFD ===")
    Q, Σ, q0, F, δ = construir_afn_penultima_uno()
    print("AFN Penúltima posición:", convertir_epsilon_afn_a_afd(Q, Σ, q0, F, δ))

    print("\n=== 4. Árbol regex ===")
    expr = "(0|1)*11(0|1)*"
    arbol = construir_arbol_regex(expr)
    print("Prefijo:", a_prefijo(arbol))
    print("Postfijo:", a_postfijo(arbol))
