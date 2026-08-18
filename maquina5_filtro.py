"""
maquina5_filtro.py
------------------------------------------------------------
Maquina de Turing 5: FILTRO F (pasa-bajos)

Recibe la senal codificada de la Maquina 3, donde cada celda
contiene un simbolo del alfabeto {0,1,2,3} que codifica DOS
bits a la vez:

    simbolo 0 = senal 0, ruido 0
    simbolo 1 = senal 0, ruido 1
    simbolo 2 = senal 1, ruido 0
    simbolo 3 = senal 1, ruido 1

El filtro elimina la componente de alta frecuencia (el bit de
ruido / cos(2t)) y deja pasar solo la senal util x(t).
Esto equivale a "simbolo // 2" (division entera entre 2), es
decir, descartar el bit menos significativo -- una analogia
directa de lo que hace un filtro pasa-bajos: quedarse con el
valor "grueso" y eliminar la variacion rapida.

    0 -> 0   (senal 0)
    1 -> 0   (senal 0)
    2 -> 1   (senal 1)
    3 -> 1   (senal 1)

Es una sola pasada, en el mismo estado, sobrescribiendo cada
celda in situ (misma longitud de cinta).
------------------------------------------------------------
"""

from base_turing_machine import TuringMachine

transiciones_filtro = {
    # (estado_actual, simbolo_leido) : (simbolo_a_escribir, movimiento, estado_siguiente)

    ("q0", "0"): ("0", "R", "q0"),   # senal 0, sin ruido -> deja pasar 0
    ("q0", "1"): ("0", "R", "q0"),   # senal 0, con ruido -> filtra el ruido, deja 0
    ("q0", "2"): ("1", "R", "q0"),   # senal 1, sin ruido -> deja pasar 1
    ("q0", "3"): ("1", "R", "q0"),   # senal 1, con ruido -> filtra el ruido, deja 1

    ("q0", "_"): ("_", "S", "qf"),
}

estado_inicial = "q0"
estados_aceptacion = {"qf"}


if __name__ == "__main__":
    # senal codificada (senal+ruido), tal como sale de la Maquina 3
    senal_codificada = "032"

    mt = TuringMachine(
        transiciones=transiciones_filtro,
        estado_inicial=estado_inicial,
        estados_aceptacion=estados_aceptacion,
    )
    mt.cargar_cinta(senal_codificada)

    print(f"Senal codificada (senal+ruido) de entrada: {senal_codificada}")
    aceptado = mt.ejecutar(verbose=True)
    print(f"Senal filtrada x(t) recuperada:            {mt.cinta}")
    print(f"Aceptado: {aceptado}")