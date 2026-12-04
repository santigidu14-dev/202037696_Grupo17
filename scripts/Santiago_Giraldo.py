""" ESCENARIO 1: Control de temperatura en autoclave de alimentos 
    con sensor: MAX31855
"""

sistema_activo = True
temperatura = 110.0
lectura = 0
MAX_LECTURAS = 10

while sistema_activo and lectura < MAX_LECTURAS:
    lectura += 1

    if temperatura > 130:
        print(f"Lectura {lectura}: {temperatura:.1f} °C")
        print("ALERTA CRÍTICA: Parada de emergencia")
        sistema_activo = False

    elif temperatura < 115:
        print(f"Lectura {lectura}: {temperatura:.1f} °C")
        print("Estado: Calentando autoclave")
        temperatura += 2

    elif 115 <= temperatura <= 121:
        print(f"Lectura {lectura}: {temperatura:.1f} °C")
        print("Estado: Fase estable de esterilización")
        temperatura += 1

    else:
        print(f"Lectura {lectura}: {temperatura:.1f} °C")
        print("Estado: Enfriamiento activo")
        temperatura -= 3

if lectura >= MAX_LECTURAS and sistema_activo:
    print("Fin de la simulación: se alcanzó el límite de lecturas.")
