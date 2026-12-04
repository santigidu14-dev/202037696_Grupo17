
# PASO 4
# Estudiante: Santiago Giraldo Duque 
# Escenario 3: Medidor de Flujo Ultrasónico TUF-2000M

# Diccionario anidado corregido en el Paso 3
modbus_tuf = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input"
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding"
    }
}

# Aqui relacionamos los nombres con las direcciones
nombres_registros = {
    "caudal instantaneo": "0x01",
    "velocidad del fluido": "0x03",
    "totalizador positivo": "0x09"
}

# Luego limitamos el número de consultas
MAX_CONSULTAS = 5
consultas = 0

print("======================================")
print(" CONSULTA DE REGISTROS MODBUS - TUF-2000M")
print("======================================")
print("Registros disponibles:")
print("0x01 - Caudal instantaneo")
print("0x03 - Velocidad del fluido")
print("0x09 - Totalizador positivo")

while consultas < MAX_CONSULTAS:
    entrada = input(
        "\nIngrese direccion hexadecimal o nombre del registro: "
    ).strip().lower()

    # Buscar primero si se ingreso el nombre del registro
    if entrada in nombres_registros:
        direccion = nombres_registros.get(entrada)
    else:
        direccion = entrada

    # Consultar el diccionario de forma segura
    datos = modbus_tuf.get(direccion)

    if datos is not None:
        print("\nRegistro encontrado:", direccion)
        print("Unidad:", datos.get("unit", "No disponible"))
        print("Multiplicador:", datos.get("multiplier", "No disponible"))
        print("Tipo Modbus:", datos.get("modbus_type", "No disponible"))
    else:
        print("\nError: registro no encontrado.")
        print("Verifique la direccion o el nombre ingresado.")

    consultas += 1
    print("Consulta", consultas, "de", MAX_CONSULTAS)

print("\nFin del programa. Se alcanzo el limite de consultas.")
