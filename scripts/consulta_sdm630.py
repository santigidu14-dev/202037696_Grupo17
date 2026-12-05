
"""
Tarea 3 - Consulta del mapa de registros SDM630.
Comunicación RS485 / Modbus RTU. 
"""

from diccionarios.mapa_registros import (
    POWER_SDM,
    NOMBRES_REGISTRO
)


MAX_CONSULTAS = 5
MAX_INTENTOS_ESCLAVO = 3

DIR_ESCLAVO_MIN = 1
DIR_ESCLAVO_MAX = 247


def pedir_direccion_esclavo():
    """Solicita y valida la dirección RS485 del esclavo."""
    for intento in range(1, MAX_INTENTOS_ESCLAVO + 1):
        texto = input(
            f"Dirección RS485 ({DIR_ESCLAVO_MIN}-"
            f"{DIR_ESCLAVO_MAX}) "
            f"[intento {intento}/{MAX_INTENTOS_ESCLAVO}]: "
        ).strip()

        if (
            texto.isdigit()
            and DIR_ESCLAVO_MIN <= int(texto) <= DIR_ESCLAVO_MAX
        ):
            return int(texto)

        print("Dirección fuera de rango Modbus RTU.")

    return None


def normalizar_direccion(texto):
    """Convierte una dirección hexadecimal a formato normalizado."""
    try:
        valor = int(texto, 16)
    except ValueError:
        return None

    return f"0x{valor:02X}"


def mostrar_registro(direccion, datos):
    """Muestra las especificaciones del registro consultado."""
    print(f"\n--- Registro {direccion} ---")
    print(f"Fase: {datos.get('phase', 'N/D')}")
    print(f"Formato: {datos.get('data_format', 'N/D')}")
    print(
        "Umbral de alarma: "
        f"{datos.get('alarm_threshold', 'N/D')}"
    )


def main():
    """Controla el proceso de consulta de registros."""
    esclavo = pedir_direccion_esclavo()

    if esclavo is None:
        print("Se agotaron los intentos. Fin del programa.")
        return

    print(
        f"\nConsultando el esclavo Modbus RTU "
        f"número {esclavo:03d}"
    )

    consultas = 0

    while consultas < MAX_CONSULTAS:
        entrada = input(
            f"\n[{consultas + 1}/{MAX_CONSULTAS}] "
            "Dirección hex o nombre del registro "
            "(o 'salir'): "
        ).strip().lower()

        if entrada == "salir":
            break

        consultas += 1

        direccion = (
            NOMBRES_REGISTRO.get(entrada)
            or normalizar_direccion(entrada)
        )

        datos = POWER_SDM.get(direccion) if direccion else None

        if datos is None:
            print(
                "Error: el registro no existe en "
                "el mapa del SDM630."
            )
        else:
            mostrar_registro(direccion, datos)

    print("\nFin de la sesión de consulta.")


if __name__ == "__main__":
    main()
