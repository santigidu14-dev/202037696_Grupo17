
""" 
Mapa de registros del medidor Eastron SDM630.
Comunicación RS485 mediante protocolo Modbus RTU.
"""


POWER_SDM = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52
    }
}


NOMBRES_REGISTRO = {
    "voltaje l1": "0x00",
    "corriente l1": "0x06",
    "frecuencia de red": "0x46"
}
