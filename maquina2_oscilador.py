"""
maquina2_oscilador.py
------------------------------------------------------------
Maquina de Turing 2: OSCILADOR (Tx)
Genera la portadora cos(t), simplificada como una secuencia
alternante de fase: 0,1,0,1,... (0 = fase +1, 1 = fase -1)

Convencion de entrada:
- Cadena en UNARIO de "1"s. Su longitud indica cuantos pulsos
  de portadora generar (uno por cada bit del mensaje x(t)).
  Ejemplo: "111" -> generar 3 pulsos (para un mensaje de 3 bits).

Esta salida debe coincidir con el patron de fases q0/q1
usado internamente por la Maquina 1 (modulador), para que
ambas sean consistentes al conectarlas en ejecutar.py.
------------------------------------------------------------
"""

from base_turing_machine import TuringMachine

transiciones_oscilador = {
    # (estado_actual, simbolo_leido) : (simbolo_a_escribir, movimiento, estado_siguiente)

    ("q0", "1"): ("0", "R", "q1"),   # fase 0 -> escribe '0' (no invierte)
    ("q1", "1"): ("1", "R", "q0"),   # fase 1 -> escribe '1' (invierte)

    # al llegar al blanco (fin de los pulsos), la maquina se detiene y acepta
    ("q0", "_"): ("_", "S", "qf"),
    ("q1", "_"): ("_", "S", "qf"),
}

estado_inicial = "q0"
estados_aceptacion = {"qf"}


if __name__ == "__main__":
    # numero de pulsos = longitud del mensaje x(t) (ej. "011" -> 3 pulsos -> "111")
    num_pulsos = "111"

    mt = TuringMachine(
        transiciones=transiciones_oscilador,
        estado_inicial=estado_inicial,
        estados_aceptacion=estados_aceptacion,
    )
    mt.cargar_cinta(num_pulsos)

    print(f"Pulsos solicitados (unario): {num_pulsos}")
    aceptado = mt.ejecutar(verbose=True)
    print(f"Portadora generada cos(t):   {mt.cinta}")
    print(f"Aceptado: {aceptado}")