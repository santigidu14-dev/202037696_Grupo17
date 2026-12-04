"""Modulo C: monitoreo de histeresis en presion hidraulica (Tarea 4).

Version optimizada: recorre la lista una sola vez y no crea copias.
"""

UMBRAL_BAR = 5.0


def verificar_cambios_histeresis(lecturas, umbral=UMBRAL_BAR):
    """Cuenta las veces que la presion cruza el umbral."""
    cambios = 0
    for i in range(1, len(lecturas)):
        actual = lecturas[i] > umbral
        previo = lecturas[i - 1] > umbral
        if actual != previo:
            cambios += 1
    return cambios
