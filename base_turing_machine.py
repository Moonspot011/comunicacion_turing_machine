"""
base_turing_machine.py
------------------------------------------------------------
Estructura base y genérica para todas las Máquinas de Turing
del sistema (Máquinas 1-5: modulador, oscilador Tx, demodulador,
oscilador Rx, filtro).

La idea es que ESTA estructura no cambia entre máquinas.
Lo único que cambiará entre archivos (maquina1.py, maquina2.py,
maquina3.py, etc.) es el DICCIONARIO DE TRANSICIONES ("tarjetas
de estado") y el símbolo/estado inicial de cada una.

Cada máquina concreta hará:

    from base_turing_machine import TuringMachine

    transiciones = {
        (estado_actual, simbolo_leido): (simbolo_a_escribir, movimiento, estado_siguiente),
        ...
    }

    mt = TuringMachine(
        transiciones=transiciones,
        estado_inicial="q0",
        estados_aceptacion={"qf"},
    )
    mt.cargar_cinta("101101")
    mt.ejecutar()
------------------------------------------------------------
"""

from typing import Dict, Tuple, Optional, Set


# ============================================================
# 1. LA CINTA (Tape)
# ============================================================
class Cinta:
    """
    Representa una cinta infinita (en ambas direcciones) usando
    un diccionario: {posicion: simbolo}.

    Las posiciones no escritas se consideran BLANCO ('_') por defecto,
    simulando una cinta vacía infinita sin gastar memoria real.
    """

    def __init__(self, simbolo_blanco: str = "_"):
        self.simbolo_blanco = simbolo_blanco
        self.celdas: Dict[int, str] = {}

    def leer(self, posicion: int) -> str:
        """Lee el símbolo en una posición. Si nunca se escribió, retorna blanco."""
        return self.celdas.get(posicion, self.simbolo_blanco)

    def escribir(self, posicion: int, simbolo: str) -> None:
        """Escribe un símbolo en una posición de la cinta."""
        self.celdas[posicion] = simbolo

    def cargar(self, cadena: str, inicio: int = 0) -> None:
        """Carga una cadena inicial en la cinta a partir de 'inicio'."""
        for i, s in enumerate(cadena):
            self.escribir(inicio + i, s)

    def __str__(self) -> str:
        """Representación visual de la parte 'ocupada' de la cinta."""
        if not self.celdas:
            return self.simbolo_blanco
        min_pos = min(self.celdas.keys())
        max_pos = max(self.celdas.keys())
        return "".join(self.leer(p) for p in range(min_pos, max_pos + 1))


# ============================================================
# 2. EL CABEZAL (Head)
# ============================================================
class Cabezal:
    """
    Representa el cabezal de lectura/escritura.
    Se puede mover a la izquierda (L), a la derecha (R)
    o quedarse quieto (S), sobre la cinta.
    """

    IZQUIERDA = "L"
    DERECHA = "R"
    QUIETO = "S"

    def __init__(self, posicion_inicial: int = 0):
        self.posicion = posicion_inicial

    def mover(self, direccion: str) -> None:
        if direccion == self.DERECHA:
            self.posicion += 1
        elif direccion == self.IZQUIERDA:
            self.posicion -= 1
        elif direccion == self.QUIETO:
            pass
        else:
            raise ValueError(f"Movimiento inválido: {direccion}. Use 'L', 'R' o 'S'.")


# ============================================================
# 3. LA MÁQUINA DE TURING (motor genérico)
# ============================================================
class TuringMachine:
    """
    Motor genérico de ejecución de una Máquina de Turing.

    Parámetros
    ----------
    transiciones : dict
        Diccionario "tarjetas de estado" con la forma:
            (estado_actual, simbolo_leido) -> (simbolo_escribir, movimiento, estado_siguiente)
    estado_inicial : str
        Estado en el que arranca la máquina (ej: "q0").
    estados_aceptacion : set
        Conjunto de estados finales/de aceptación (ej: {"qf"}).
    simbolo_blanco : str
        Símbolo que representa una celda vacía en la cinta.
    """

    def __init__(
        self,
        transiciones: Dict[Tuple[str, str], Tuple[str, str, str]],
        estado_inicial: str = "q0",
        estados_aceptacion: Optional[Set[str]] = None,
        simbolo_blanco: str = "_",
    ):
        self.transiciones = transiciones
        self.estado_inicial = estado_inicial
        self.estado_actual = estado_inicial
        self.estados_aceptacion = estados_aceptacion or set()
        self.cinta = Cinta(simbolo_blanco)
        self.cabezal = Cabezal(posicion_inicial=0)
        self.pasos_ejecutados = 0
        self.historial = []  # guarda (estado, posicion, cinta) en cada paso

    def cargar_cinta(self, cadena: str, inicio: int = 0) -> None:
        """Carga la cadena de entrada en la cinta, vacía por defecto."""
        self.cinta.cargar(cadena, inicio)
        self.cabezal.posicion = inicio

    def reiniciar(self) -> None:
        """Reinicia la máquina a su estado inicial con cinta vacía."""
        self.estado_actual = self.estado_inicial
        self.cinta = Cinta(self.cinta.simbolo_blanco)
        self.cabezal = Cabezal(posicion_inicial=0)
        self.pasos_ejecutados = 0
        self.historial = []

    def paso(self) -> bool:
        """
        Ejecuta UN solo paso de la máquina.
        Retorna False si no hay transición definida (la máquina se detiene).
        Retorna True si el paso se ejecutó correctamente.
        """
        simbolo_actual = self.cinta.leer(self.cabezal.posicion)
        clave = (self.estado_actual, simbolo_actual)

        if clave not in self.transiciones:
            # No hay tarjeta definida para (estado, símbolo) -> la máquina para
            return False

        simbolo_escribir, movimiento, estado_siguiente = self.transiciones[clave]

        # Guardar snapshot antes de aplicar el cambio
        self.historial.append(
            (self.estado_actual, self.cabezal.posicion, str(self.cinta))
        )

        self.cinta.escribir(self.cabezal.posicion, simbolo_escribir)
        self.cabezal.mover(movimiento)
        self.estado_actual = estado_siguiente
        self.pasos_ejecutados += 1
        return True

    def ejecutar(self, max_pasos: int = 10000, verbose: bool = False) -> bool:
        """
        Ejecuta la máquina hasta que:
        - no haya transición posible (se detiene), o
        - se alcance max_pasos (para evitar loops infinitos).

        Retorna True si terminó en un estado de aceptación.
        """
        while self.pasos_ejecutados < max_pasos:
            if verbose:
                print(
                    f"Paso {self.pasos_ejecutados}: estado={self.estado_actual}, "
                    f"pos={self.cabezal.posicion}, cinta='{self.cinta}'"
                )
            if not self.paso():
                break

        acepta = self.estado_actual in self.estados_aceptacion
        if verbose:
            print(
                f"--- Fin. Estado final: {self.estado_actual}, "
                f"Aceptado: {acepta}, Cinta final: '{self.cinta}' ---"
            )
        return acepta


# ============================================================
# EJEMPLO MÍNIMO DE USO (solo para probar que la base funciona)
# ============================================================
if __name__ == "__main__":
    # Ejemplo de juguete: máquina que simplemente se mueve a la derecha
    # escribiendo 'X' hasta encontrar un blanco, y termina.
    transiciones_ejemplo = {
        ("q0", "1"): ("X", Cabezal.DERECHA, "q0"),
        ("q0", "_"): ("_", Cabezal.QUIETO, "qf"),
    }

    mt = TuringMachine(
        transiciones=transiciones_ejemplo,
        estado_inicial="q0",
        estados_aceptacion={"qf"},
    )
    mt.cargar_cinta("111")
    mt.ejecutar(verbose=True)
