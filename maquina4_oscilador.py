"""
maquina4_oscilador.py
------------------------------------------------------------
Maquina de Turing 4: OSCILADOR (Rx)
Genera la portadora LOCAL cos(t) del receptor, con la misma
alternancia de fase que la Maquina 2: 0,1,0,1,...
(0 = fase +1, 1 = fase -1)

Misma funcion y mismo diccionario de transiciones que la
Maquina 2, ya que ambos osciladores deben producir patrones
de fase identicos y sincronizados para que la demodulacion
en la Maquina 3 funcione correctamente.

Convencion de entrada:
- Cadena en UNARIO de "1"s. Su longitud indica cuantos pulsos
  de portadora generar (uno por cada bit de la senal recibida).
  Ejemplo: "111" -> generar 3 pulsos.
------------------------------------------------------------
"""

from base_turing_machine import TuringMachine

transiciones_oscilador_rx = {
    # (estado_actual, simbolo_leido) : (simbolo_a_escribir, movimiento, estado_siguiente)

    ("q0", "1"): ("0", "R", "q1"),   # fase 0 -> escribe '0' (no invierte)
    ("q1", "1"): ("1", "R", "q0"),   # fase 1 -> escribe '1' (invierte)

    ("q0", "_"): ("_", "S", "qf"),
    ("q1", "_"): ("_", "S", "qf"),
}

estado_inicial = "q0"
estados_aceptacion = {"qf"}


if __name__ == "__main__":
    # numero de pulsos = longitud de la senal recibida (ej. "001" -> 3 pulsos -> "111")
    num_pulsos = "111"

    mt = TuringMachine(
        transiciones=transiciones_oscilador_rx,
        estado_inicial=estado_inicial,
        estados_aceptacion=estados_aceptacion,
    )
    mt.cargar_cinta(num_pulsos)

    print(f"Pulsos solicitados (unario):     {num_pulsos}")
    aceptado = mt.ejecutar(verbose=True)
    print(f"Portadora local generada cos(t): {mt.cinta}")
    print(f"Aceptado: {aceptado}")