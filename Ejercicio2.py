# ===============================
# AFD del ejercicio 2
# ===============================

# Definición de transiciones del AFD (según tu tabla)
afd = {
    # Estado {q0,q1}
    ("{q0,q1}", "0"): "{q1,q4}",
    ("{q0,q1}", "1"): "{q1,q4}",
    ("{q0,q1}", "2"): "{q1,q4}",
    ("{q0,q1}", "3"): "{q1,q4}",
    ("{q0,q1}", "4"): "{q1,q4}",
    ("{q0,q1}", "5"): "{q1,q4}",
    ("{q0,q1}", "6"): "{q1,q4}",
    ("{q0,q1}", "7"): "{q1,q4}",
    ("{q0,q1}", "8"): "{q1,q4}",
    ("{q0,q1}", "9"): "{q1,q4}",
    ("{q0,q1}", "+"): "{q1}",
    ("{q0,q1}", "-"): "{q1}",
    ("{q0,q1}", "."): "{q2}",

    # Estado {q1,q4}
    ("{q1,q4}", "0"): "{q1,q4}",
    ("{q1,q4}", "1"): "{q1,q4}",
    ("{q1,q4}", "2"): "{q1,q4}",
    ("{q1,q4}", "3"): "{q1,q4}",
    ("{q1,q4}", "4"): "{q1,q4}",
    ("{q1,q4}", "5"): "{q1,q4}",
    ("{q1,q4}", "6"): "{q1,q4}",
    ("{q1,q4}", "7"): "{q1,q4}",
    ("{q1,q4}", "8"): "{q1,q4}",
    ("{q1,q4}", "9"): "{q1,q4}",
    ("{q1,q4}", "."): "{q2,q3,q5}",

    # Estado {q1}
    ("{q1}", "0"): "{q1,q4}",
    ("{q1}", "1"): "{q1,q4}",
    ("{q1}", "2"): "{q1,q4}",
    ("{q1}", "3"): "{q1,q4}",
    ("{q1}", "4"): "{q1,q4}",
    ("{q1}", "5"): "{q1,q4}",
    ("{q1}", "6"): "{q1,q4}",
    ("{q1}", "7"): "{q1,q4}",
    ("{q1}", "8"): "{q1,q4}",
    ("{q1}", "9"): "{q1,q4}",
    ("{q1}", "."): "{q2}",

    # Estado {q2}
    ("{q2}", "0"): "{q2,q3,q5}",
    ("{q2}", "1"): "{q2,q3,q5}",
    ("{q2}", "2"): "{q2,q3,q5}",
    ("{q2}", "3"): "{q2,q3,q5}",
    ("{q2}", "4"): "{q2,q3,q5}",
    ("{q2}", "5"): "{q2,q3,q5}",
    ("{q2}", "6"): "{q2,q3,q5}",
    ("{q2}", "7"): "{q2,q3,q5}",
    ("{q2}", "8"): "{q2,q3,q5}",
    ("{q2}", "9"): "{q2,q3,q5}",

    # Estado {q2,q3,q5} (aceptación)
    ("{q2,q3,q5}", "0"): "{q3,q5}",
    ("{q2,q3,q5}", "1"): "{q3,q5}",
    ("{q2,q3,q5}", "2"): "{q3,q5}",
    ("{q2,q3,q5}", "3"): "{q3,q5}",
    ("{q2,q3,q5}", "4"): "{q3,q5}",
    ("{q2,q3,q5}", "5"): "{q3,q5}",
    ("{q2,q3,q5}", "6"): "{q3,q5}",
    ("{q2,q3,q5}", "7"): "{q3,q5}",
    ("{q2,q3,q5}", "8"): "{q3,q5}",
    ("{q2,q3,q5}", "9"): "{q3,q5}",

    # Estado {q3,q5} (aceptación)
    ("{q3,q5}", "0"): "{q3,q5}",
    ("{q3,q5}", "1"): "{q3,q5}",
    ("{q3,q5}", "2"): "{q3,q5}",
    ("{q3,q5}", "3"): "{q3,q5}",
    ("{q3,q5}", "4"): "{q3,q5}",
    ("{q3,q5}", "5"): "{q3,q5}",
    ("{q3,q5}", "6"): "{q3,q5}",
    ("{q3,q5}", "7"): "{q3,q5}",
    ("{q3,q5}", "8"): "{q3,q5}",
    ("{q3,q5}", "9"): "{q3,q5}",
}

estado_inicial = "{q0,q1}"
estados_aceptacion = ["{q2,q3,q5}", "{q3,q5}"]

# ===============================
# Función de derivación
# ===============================
def derivation(cadena):
    estado_actual = estado_inicial
    print(f"\nCadena: {cadena}")
    print(f"Estado inicial: {estado_actual}")
    for simbolo in cadena:
        nuevo_estado = afd.get((estado_actual, simbolo))
        print(f"{estado_actual} --{simbolo}--> {nuevo_estado if nuevo_estado else '∅'}")
        if not nuevo_estado:
            print("Cadena rechazada (no hay transición).")
            return
        estado_actual = nuevo_estado
    print("Aceptada:" if estado_actual in estados_aceptacion else "Rechazada.")

# ===============================
# Pruebas con las 3 cadenas
# ===============================
cadenas = ["+0.1234567", "9273.", "2025.333"]
for cadena in cadenas:
    derivation(cadena)
