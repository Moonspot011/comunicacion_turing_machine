"""
maquina1_modulador.py
------------------------------------------------------------
Maquina de Turing 1: MODULADOR
Multiplica x(t) por la portadora cos(t), simplificada como
una onda cuadrada alternante 1,0,1,0,...

Convencion:
- fase portadora 0 -> no invierte el bit leido
- fase portadora 1 -> invierte el bit leido (equivalente a *-1)
------------------------------------------------------------
"""

from base_turing_machine import TuringMachine

transiciones_modulador = {
    # (estado_actual, simbolo_leido) : (simbolo_a_escribir, movimiento, estado_siguiente)

    # portadora en fase 0 -> no invierte el bit
    ("q0", "0"): ("0", "R", "q1"),
    ("q0", "1"): ("1", "R", "q1"),

    # portadora en fase 1 -> invierte el bit (multiplicacion por -1)
    ("q1", "0"): ("1", "R", "q0"),
    ("q1", "1"): ("0", "R", "q0"),

    # al llegar al blanco (fin del mensaje), la maquina se detiene y acepta
    ("q0", "_"): ("_", "S", "qf"),
    ("q1", "_"): ("_", "S", "qf"),
}

estado_inicial = "q0"
estados_aceptacion = {"qf"}


if __name__ == "__main__":
    mensaje = "011"

    mt = TuringMachine(
        transiciones=transiciones_modulador,
        estado_inicial=estado_inicial,
        estados_aceptacion=estados_aceptacion,
    )
    mt.cargar_cinta(mensaje)

    print(f"Mensaje original x(t):     {mensaje}")
    aceptado = mt.ejecutar(verbose=True)
    print(f"Senal modulada x(t)*cos(t): {mt.cinta}")
    print(f"Aceptado: {aceptado}")