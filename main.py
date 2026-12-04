"""Programa principal: ejecuta los tres modulos del sistema integrado."""

import time

from diccionarios.diccionario_datos import mostrar_registro
from scripts.modulo_histeresis import verificar_cambios_histeresis
from scripts.modulo_presion_gas import monitorear


def main():
    mostrar_registro(0x3B)
    mostrar_registro(0x99)

    lecturas_gas = [1.5, 3.0, 4.8, 6.2, 3.0]
    print("Acciones gas natural:", monitorear(lecturas_gas))

    historico_presion_bar = [1.2, 3.4, 5.6, 2.1, 4.5] * 3000
    inicio = time.perf_counter()
    cambios = verificar_cambios_histeresis(historico_presion_bar)
    duracion = time.perf_counter() - inicio
    print(f"Cambios de histeresis: {cambios} en {duracion:.4f} s")


if __name__ == "__main__":
    main()
