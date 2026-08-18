"""
ejecutar.py
------------------------------------------------------------
ORQUESTADOR del sistema completo de transmision digital.

Encadena las 5 Maquinas de Turing simulando el flujo real:

    x(t) --[M1: modulador]--> x(t)cos(t) --canal-->
        --[M3: demodulador]--> señal+ruido --[M5: filtro]--> x(t)

Los osciladores (M2 para Tx, M4 para Rx) se ejecutan tambien,
de forma independiente, para verificar que ambos generan la
MISMA portadora (sincronizacion Tx/Rx) -- aunque M1 y M3 ya
llevan su propia alternancia de fase interna y no necesitan
leer literalmente la cinta de M2/M4 para funcionar.

Uso:
    python3 ejecutar.py            -> corre con mensaje de ejemplo "011"
    python3 ejecutar.py 1011001    -> corre con el mensaje que quieras
------------------------------------------------------------
"""

import sys

from base_turing_machine import TuringMachine
from maquina1_modulador import transiciones_modulador
from maquina2_oscilador import transiciones_oscilador
from maquina3_demodulador import transiciones_demodulador_v2
from maquina4_oscilador import transiciones_oscilador_rx
from maquina5_filtro import transiciones_filtro
from maquina6_verificador import transiciones_verificador


def correr_maquina(nombre, transiciones, entrada, verbose=False):
    """
    Crea, carga y ejecuta una Maquina de Turing con las
    transiciones y la entrada dadas. Retorna la cinta final
    (sin el simbolo de blanco sobrante) y si fue aceptada.
    """
    mt = TuringMachine(
        transiciones=transiciones,
        estado_inicial="q0",
        estados_aceptacion={"qf"},
    )
    mt.cargar_cinta(entrada)
    aceptado = mt.ejecutar(verbose=verbose)

    # la cinta final puede traer un simbolo de blanco '_' extra al final
    resultado = str(mt.cinta).rstrip("_")

    print(f"[{nombre}] entrada: '{entrada}'  ->  salida: '{resultado}'  "
          f"(aceptado: {aceptado}, pasos: {mt.pasos_ejecutados})")

    return resultado, aceptado


def main():
    # -----------------------------------------------------
    # 1. Mensaje a transmitir
    # -----------------------------------------------------
    mensaje = sys.argv[1] if len(sys.argv) > 1 else "011"

    if not all(c in "01" for c in mensaje):
        print("Error: el mensaje debe estar compuesto solo por '0' y '1'.")
        sys.exit(1)

    pulsos_portadora = "1" * len(mensaje)  # entrada unaria para los osciladores

    print("=" * 60)
    print(f"MENSAJE ORIGINAL x(t): {mensaje}")
    print("=" * 60)

    # -----------------------------------------------------
    # 2. LADO TRANSMISOR (Tx)
    # -----------------------------------------------------
    print("\n--- TRANSMISOR (Tx) ---")

    portadora_tx, _ = correr_maquina(
        "Maquina 2 - Oscilador Tx", transiciones_oscilador, pulsos_portadora
    )

    senal_modulada, _ = correr_maquina(
        "Maquina 1 - Modulador", transiciones_modulador, mensaje
    )

    # -----------------------------------------------------
    # 3. CANAL (simplemente "transporta" la señal sin cambios)
    # -----------------------------------------------------
    print("\n--- CANAL ---")
    print(f"Señal transmitida por el canal: '{senal_modulada}'")

    # -----------------------------------------------------
    # 4. LADO RECEPTOR (Rx)
    # -----------------------------------------------------
    print("\n--- RECEPTOR (Rx) ---")

    portadora_rx, _ = correr_maquina(
        "Maquina 4 - Oscilador Rx", transiciones_oscilador_rx, pulsos_portadora
    )

    # verificacion de sincronizacion entre osciladores Tx y Rx
    sincronizados = portadora_tx == portadora_rx
    print(f"¿Osciladores Tx y Rx sincronizados? {sincronizados} "
          f"(Tx='{portadora_tx}' vs Rx='{portadora_rx}')")

    senal_demodulada, _ = correr_maquina(
        "Maquina 3 - Demodulador", transiciones_demodulador_v2, senal_modulada
    )

    mensaje_recuperado, _ = correr_maquina(
        "Maquina 5 - Filtro", transiciones_filtro, senal_demodulada
    )

    # -----------------------------------------------------
    # 5. VERIFICACION DE INTEGRIDAD (checksum: #0 == #1)
    # -----------------------------------------------------
    print("\n--- VERIFICACION DE INTEGRIDAD ---")

    _, integridad_recuperado = correr_maquina(
        "Maquina 6 - Verificador (#0 == #1)",
        transiciones_verificador,
        mensaje_recuperado,
    )
    print(f"¿Mensaje recuperado tiene igual cantidad de 0s y 1s? "
          f"{'SI' if integridad_recuperado else 'NO'}")

    # -----------------------------------------------------
    # 6. VERIFICACION FINAL
    # -----------------------------------------------------
    print("\n" + "=" * 60)
    print(f"MENSAJE ORIGINAL:   {mensaje}")
    print(f"MENSAJE RECUPERADO: {mensaje_recuperado}")
    exito = mensaje == mensaje_recuperado
    print(f"¿Transmision exitosa (mensajes identicos)? {'SI ✅' if exito else 'NO ❌'}")
    print(f"¿Integridad del mensaje recuperado (checksum)? "
          f"{'SI ✅' if integridad_recuperado else 'NO ❌'}")
    print("=" * 60)


if __name__ == "__main__":
    main()