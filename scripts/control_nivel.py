
"""
Tarea 2 - Control automático de nivel.
Sensor de nivel VEGAPULS 31.
"""

 
ALTURA_INICIAL = 10.0
ALTURA_MIN = 0.0
ALTURA_MAX = 20.0 

UMBRAL_BAJO = 3.0
UMBRAL_ALTO = 17.0

MAX_MUESTRAS = 30


def controlar_nivel():
    """Simula el control automático del nivel del tanque."""
    altura = ALTURA_INICIAL

    for muestra in range(MAX_MUESTRAS):
        if altura <= ALTURA_MIN or altura >= ALTURA_MAX:
            print(
                f"ERROR: Falla de lectura del sensor "
                f"({altura:.1f} m)"
            )
            break

        elif altura < UMBRAL_BAJO:
            print(
                f"Control: Bomba encendida - "
                f"Nivel bajo ({altura:.1f} m)"
            )
            altura += 1.0

        elif altura <= UMBRAL_ALTO:
            print(
                f"Control: Operación hidráulica normal "
                f"({altura:.1f} m)"
            )
            altura += 0.4

        else:
            print(
                f"Control: Bomba apagada - "
                f"Tanque lleno ({altura:.1f} m)"
            )
            altura -= 0.8

    else:
        print(
            f"Monitoreo detenido tras "
            f"{MAX_MUESTRAS} muestras"
        )


if __name__ == "__main__":
    controlar_nivel()
