"""
maquina6_verificador.py
------------------------------------------------------------
Maquina de Turing 6: VERIFICADOR DE INTEGRIDAD (checksum)

Reconoce el lenguaje L = { w : #0(w) = #1(w) }
(igual cantidad de ceros que de unos en el mensaje).

ESTE ES EL COMPONENTE QUE JUSTIFICA EL USO DE UNA MAQUINA DE
TURING REAL (y no un automata finito) en el proyecto:

L es DEMOSTRABLEMENTE NO REGULAR (se prueba formalmente con el
Lema del Bombeo / Pumping Lemma para lenguajes regulares).
Ningun automata finito, sin importar cuantos estados tenga,
puede reconocer este lenguaje para entradas de longitud
arbitraria, porque necesitaria "contar" una cantidad no
acotada de simbolos y compararla -- y un automata finito solo
tiene memoria fija (su estado actual).

Esta maquina SI resuelve el problema porque usa la cinta como
MEMORIA DE TRABAJO (marcando simbolos ya emparejados) y hace
MOVIMIENTO BIDIRECCIONAL genuino (izquierda Y derecha, no solo
una pasada de ida), caracteristicas exclusivas de una Maquina
de Turing.

ALGORITMO (clasico):
  1. Buscar el primer simbolo sin marcar desde la izquierda.
  2. Si es '0' -> marcarlo 'X' y buscar un '1' sin marcar a la
     derecha -> marcarlo 'Y'.
     Si es '1' -> marcarlo 'Y' y buscar un '0' sin marcar a la
     derecha -> marcarlo 'X'.
  3. Si no se encuentra pareja -> RECHAZAR (cantidades distintas).
  4. Si se empareja, regresar el cabezal al inicio de la cinta
     y repetir desde el paso 1.
  5. Si al llegar al inicio ya no quedan '0'/'1' sin marcar ->
     ACEPTAR (cantidades iguales).
------------------------------------------------------------
"""

from base_turing_machine import TuringMachine

transiciones_verificador = {
    # (estado_actual, simbolo_leido) : (simbolo_a_escribir, movimiento, estado_siguiente)

    # --- q0: buscar el primer simbolo SIN marcar desde la posicion actual ---
    ("q0", "0"): ("X", "R", "seek1"),   # encontro '0' -> marcarlo, buscar '1' pareja
    ("q0", "1"): ("Y", "R", "seek0"),   # encontro '1' -> marcarlo, buscar '0' pareja
    ("q0", "X"): ("X", "R", "q0"),      # ya marcado, seguir buscando
    ("q0", "Y"): ("Y", "R", "q0"),      # ya marcado, seguir buscando
    ("q0", "_"): ("_", "S", "qf"),      # no quedan simbolos sin marcar -> ACEPTA

    # --- seek1: moviendose a la derecha, buscando un '1' SIN marcar ---
    ("seek1", "0"): ("0", "R", "seek1"),   # saltar 0 sin marcar (se procesara despues)
    ("seek1", "X"): ("X", "R", "seek1"),   # saltar ya marcados
    ("seek1", "Y"): ("Y", "R", "seek1"),
    ("seek1", "1"): ("Y", "L", "return"),  # encontro pareja -> marcar y regresar
    # ("seek1", "_"): sin transicion -> se detiene sin aceptar (no hay pareja '1')

    # --- seek0: moviendose a la derecha, buscando un '0' SIN marcar ---
    ("seek0", "1"): ("1", "R", "seek0"),
    ("seek0", "X"): ("X", "R", "seek0"),
    ("seek0", "Y"): ("Y", "R", "seek0"),
    ("seek0", "0"): ("X", "L", "return"),
    # ("seek0", "_"): sin transicion -> se detiene sin aceptar (no hay pareja '0')

    # --- return: regresar el cabezal hasta el inicio de la cinta ---
    ("return", "0"): ("0", "L", "return"),
    ("return", "1"): ("1", "L", "return"),
    ("return", "X"): ("X", "L", "return"),
    ("return", "Y"): ("Y", "L", "return"),
    ("return", "_"): ("_", "R", "q0"),   # llego antes del inicio -> avanzar 1 y reiniciar busqueda
}

estado_inicial = "q0"
estados_aceptacion = {"qf"}


if __name__ == "__main__":
    casos_de_prueba = [
        "0011",     # 2 ceros, 2 unos -> debe ACEPTAR
        "011",      # 1 cero,  2 unos -> debe RECHAZAR
        "0101",     # 2 ceros, 2 unos -> debe ACEPTAR
        "000111",   # 3 ceros, 3 unos -> debe ACEPTAR
        "0001",     # 3 ceros, 1 uno  -> debe RECHAZAR
        "",         # vacio: 0=0      -> debe ACEPTAR
    ]

    for entrada in casos_de_prueba:
        mt = TuringMachine(
            transiciones=transiciones_verificador,
            estado_inicial=estado_inicial,
            estados_aceptacion=estados_aceptacion,
        )
        mt.cargar_cinta(entrada)
        aceptado = mt.ejecutar(max_pasos=5000, verbose=False)

        ceros = entrada.count("0")
        unos = entrada.count("1")
        esperado = (ceros == unos)
        resultado = "OK" if aceptado == esperado else "FALLO"

        print(f"entrada='{entrada}' (#0={ceros}, #1={unos}) -> "
              f"aceptado={aceptado} (esperado={esperado}) [{resultado}] "
              f"pasos={mt.pasos_ejecutados}")