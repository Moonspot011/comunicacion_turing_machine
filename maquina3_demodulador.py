"""
maquina3_demodulador.py
------------------------------------------------------------
Maquina de Turing 3: DEMODULADOR (mezclador Rx) -- v2 con ruido

Multiplica la senal recibida x(t)*cos(t) por la portadora local
cos(t), igual que en la version simple (alternancia de fase
q0=no invierte, q1=invierte).

DIFERENCIA v2: para simular la componente de alta frecuencia
cos(2t) presente en x(t)*cos^2(t) = x(t)*(1+cos(2t))/2 del caso
analogico real, esta version escribe en CADA CELDA un simbolo
que codifica DOS bits a la vez (senal util + ruido de alta
frecuencia), usando el alfabeto {0,1,2,3}:

    simbolo 0 = senal 0, ruido 0
    simbolo 1 = senal 0, ruido 1
    simbolo 2 = senal 1, ruido 0
    simbolo 3 = senal 1, ruido 1

El ruido alterna 0,1,0,1,... en cada celda (misma cadencia que
la fase de demodulacion). La cinta mantiene el mismo tamano
que la entrada (una celda por bit), sin necesidad de desplazar
simbolos. Sera trabajo de la Maquina 5 (filtro) descartar el
bit de ruido y quedarse solo con la senal util.
------------------------------------------------------------
"""

from base_turing_machine import TuringMachine

transiciones_demodulador_v2 = {
    # (estado_actual, simbolo_leido) : (simbolo_a_escribir, movimiento, estado_siguiente)
    # estado q0 = fase demod 0 (no invierte) + fase ruido 0
    # estado q1 = fase demod 1 (invierte)    + fase ruido 1

    ("q0", "0"): ("0", "R", "q1"),   # senal=0 (sin invertir), ruido=0 -> simbolo 0
    ("q0", "1"): ("2", "R", "q1"),   # senal=1 (sin invertir), ruido=0 -> simbolo 2

    ("q1", "0"): ("3", "R", "q0"),   # senal=1 (invertido),    ruido=1 -> simbolo 3
    ("q1", "1"): ("1", "R", "q0"),   # senal=0 (invertido),    ruido=1 -> simbolo 1

    ("q0", "_"): ("_", "S", "qf"),
    ("q1", "_"): ("_", "S", "qf"),
}

estado_inicial = "q0"
estados_aceptacion = {"qf"}


if __name__ == "__main__":
    # senal recibida x(t)*cos(t), tal como sale de la Maquina 1
    senal_recibida = "001"

    mt = TuringMachine(
        transiciones=transiciones_demodulador_v2,
        estado_inicial=estado_inicial,
        estados_aceptacion=estados_aceptacion,
    )
    mt.cargar_cinta(senal_recibida)

    print(f"Senal recibida x(t)*cos(t):          {senal_recibida}")
    aceptado = mt.ejecutar(verbose=True)
    print(f"Senal demodulada (codificada 0-3):   {mt.cinta}")
    print("(cada simbolo codifica senal+ruido: 0/2=señal 0/1 sin ruido, 1/3=señal 0/1 con ruido)")
    print(f"Aceptado: {aceptado}")