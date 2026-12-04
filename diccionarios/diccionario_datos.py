"""Modulo A: diccionario anidado de registros del sensor MPU6050.

Sensor de un inclinometro de maquinaria pesada (Escenario 2, Tarea 3).
"""

registro_mpu = {
    0x3B: {
        "register_name": "Acelerometro X",
        "bit_mask": 0xFF,
        "sampling_rate": 100,
    },
    0x3D: {
        "register_name": "Acelerometro Y",
        "bit_mask": 0xFF,
        "sampling_rate": 100,
    },
    0x6B: {
        "register_name": "Power Management",
        "bit_mask": 0xFF,
        "sampling_rate": 100,
    },
}


def consultar_registro(direccion):
    """Devuelve el bloque de un registro o None si no existe."""
    return registro_mpu.get(direccion)


def mostrar_registro(direccion):
    """Imprime los datos del registro consultado."""
    bloque = consultar_registro(direccion)
    if bloque is None:
        print(f"Registro {hex(direccion)} no encontrado")
        return
    print(
        f"Registro {hex(direccion)}: {bloque['register_name']} | "
        f"mascara {hex(bloque['bit_mask'])} | "
        f"muestreo {bloque['sampling_rate']} Hz"
    )
