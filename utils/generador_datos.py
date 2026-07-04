"""
GENERADOR DE DATOS - Crea datos sintéticos para pruebas y demostraciones
Se usa principalmente para poblar una red de varios hospitales y así
poder demostrar el módulo de procesamiento paralelo (algoritmos/paralelos.py).
"""

import random

from datos.hospital_data import ESPECIALIDADES

NOMBRES_PACIENTES = [
    "Luis Ramos", "Carla Vega", "Pedro Nina", "Sofía Quispe", "Mario Flores",
    "Elena Ríos", "Diego Salas", "Rosa Chávez", "Iván Castro", "Lucía Mamani",
]

NOMBRES_DOCTORES = [
    "Dr. Rojas", "Dra. Paredes", "Dr. Huamán", "Dra. Tello", "Dr. Cárdenas",
]


def generar_pacientes(cantidad, id_inicial=1):
    """Genera una lista de pacientes aleatorios."""
    pacientes = []
    for i in range(cantidad):
        pacientes.append({
            "id": id_inicial + i,
            "nombre": random.choice(NOMBRES_PACIENTES),
            "especialidad": random.choice(ESPECIALIDADES),
            "gravedad": random.randint(1, 10),
            "tiempo": random.randint(1, 4),
        })
    return pacientes


def generar_doctores(cantidad, id_inicial=1):
    """Genera una lista de doctores aleatorios, todos disponibles."""
    doctores = []
    for i in range(cantidad):
        doctores.append({
            "id": id_inicial + i,
            "nombre": random.choice(NOMBRES_DOCTORES),
            "especialidad": random.choice(ESPECIALIDADES),
            "disponible": True,
        })
    return doctores


def generar_red_hospitales(n_hospitales=3, pacientes_por_hospital=6, doctores_por_hospital=3):
    """
    Genera una red de hospitales con datos sintéticos, lista para usarse
    con algoritmos.paralelos.procesar_red_hospitales().

    Returns:
        list[dict]: [{"nombre": ..., "pacientes": [...], "doctores": [...]}, ...]
    """
    hospitales = []
    for h in range(1, n_hospitales + 1):
        hospitales.append({
            "nombre": f"Hospital {h}",
            "pacientes": generar_pacientes(pacientes_por_hospital, id_inicial=h * 1000),
            "doctores": generar_doctores(doctores_por_hospital, id_inicial=h * 100),
        })
    return hospitales
