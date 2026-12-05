# TAREA 2 - ESCENARIO 5
# Monitoreo y protección del banco de baterías

chequeo_baterias = True
muestras = 0
limite_muestras = 5

while chequeo_baterias and muestras < limite_muestras:
    try:
        voltios = float(input("Ingrese el voltaje del banco de baterías: "))
    except ValueError:
        print("Error: ingrese un valor numérico válido.")
        continue

    if voltios > 30:
        print("PELIGRO: Sobretensión extrema. Fusible abierto.")
        chequeo_baterias = False

    elif voltios > 27.5:
        print("Protección: Disipador térmico activado.")

    elif voltios >= 21:
        print("Protección: Sistema operativo en flotación.")

    else:
        print("Protección: Desconexión de carga por descarga.")

    muestras += 1

print("Proceso de monitoreo finalizado.")
