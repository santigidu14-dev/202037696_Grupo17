"""Modulo B: control de presion en una red de gas natural.

Transductor XMLP010BC71F (Escenario 2, Tarea 2). El bucle se detiene tras
10 lecturas para no sobrecargar el bus.
"""

MAX_LECTURAS = 10
PRESION_MINIMA_BAR = 2.0
PRESION_MAXIMA_BAR = 4.5
PRESION_ABORTO_BAR = 6.0


def evaluar_presion(presion_bar):
    """Devuelve la accion que corresponde a una lectura de presion."""
    if presion_bar >= PRESION_ABORTO_BAR:
        return "abortar"
    elif presion_bar < PRESION_MINIMA_BAR:
        return "inyectar_gas"
    elif presion_bar <= PRESION_MAXIMA_BAR:
        return "flujo_normal"
    else:
        return "abrir_escape"


def monitorear(lecturas_bar):
    """Evalua hasta MAX_LECTURAS lecturas y se detiene si hay aborto."""
    acciones = []
    for presion_bar in lecturas_bar[:MAX_LECTURAS]:
        accion = evaluar_presion(presion_bar)
        acciones.append(accion)
        if accion == "abortar":
            break
    return acciones
