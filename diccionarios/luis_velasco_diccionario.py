# TAREA 3 - ESCENARIO 5
# Diccionario de registros del controlador solar Phocos MPPT

mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False
    }
}

nombres = {
    "PV_ARRAY": "0x10",
    "BATTERY": "0x11",
    "LOAD_RELAY": "0x15"
}

max_consultas = 5

print("================================")
print(" CONTROLADOR SOLAR PHOCOS MPPT")
print("================================")
print("Registros disponibles:")
print("0x10 - Panel solar")
print("0x11 - Batería")
print("0x15 - Relevador de salida")
print("Escriba SALIR para finalizar.")

for intento in range(1, max_consultas + 1):
    print(f"\nConsulta {intento} de {max_consultas}")
    consulta = input("Ingrese dirección o nombre: ").strip()

    if consulta.upper() == "SALIR":
        print("Consulta finalizada.")
        break

    direccion = nombres.get(consulta.upper(), consulta.lower())
    registro = mppt_phocos.get(direccion)

    if registro is not None:
        print("\nREGISTRO ENCONTRADO")
        print("Dirección:", direccion)
        print("Origen:", registro.get("hardware_source"))
        print("Valor límite:", registro.get("max_safe_value"))
        print("Estado:", registro.get("system_flag"))
    else:
        print("ERROR: Registro no encontrado.")
else:
    print("\nLímite de consultas alcanzado.")

print("\nPrograma finalizado.")
