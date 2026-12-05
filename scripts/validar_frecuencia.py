
"""
Tarea 4 - Validación de frecuencia de red.
Aplicación para supervisión de un inversor solar.
"""
 

FRECUENCIA_MIN = 59.5
FRECUENCIA_MAX = 60.5


def validar_frecuencia_red(frecuencias_nodo):
    """Valida las frecuencias registradas en el sistema."""
    frecuencias_fuera_rango = []

    for indice, frecuencia in enumerate(frecuencias_nodo):
        if (
            frecuencia < FRECUENCIA_MIN
            or frecuencia > FRECUENCIA_MAX
        ):
            frecuencias_fuera_rango.append(
                (indice, frecuencia)
            )

    if frecuencias_fuera_rango:
        print("DESFASE DETECTADO EN EL INVERSOR SOLAR")
        print(
            "Lecturas fuera de rango: "
            f"{len(frecuencias_fuera_rango)}"
        )

        for indice, frecuencia in frecuencias_fuera_rango:
            print(f"Índice {indice}: {frecuencia} Hz")

        return False

    print("Frecuencias dentro del rango seguro.")
    return True


def main():
    """Ejecuta la validación del historial de frecuencias."""
    historial_frecuencias = [
        60.1, 59.9, 60.0, 59.6, 60.4
    ] * 800

    resultado = validar_frecuencia_red(
        historial_frecuencias
    )

    print(f"Resultado de la validación: {resultado}")


if __name__ == "__main__":
    main()
