"""
ALGORITMOS PROBABILÍSTICOS - Simulación Monte Carlo
Estima el tiempo total de atención y la probabilidad de saturación
del servicio, variando aleatoriamente el tiempo de atención de cada
paciente en cada simulación.
Complejidad: O(s * n) -> s simulaciones x n pacientes
"""

import random


def simulacion_montecarlo(pacientes, doctores, simulaciones=10000):
    """
    Ejecuta una simulación Monte Carlo sobre los tiempos de atención.

    En cada simulación se recorre la lista de pacientes y se genera,
    para cada uno, un tiempo de atención aleatorio alrededor de su
    tiempo base (± 30%, con una cota mínima de 0.5h). Se acumulan los
    tiempos para estimar el tiempo total esperado y la probabilidad
    de que el servicio se sature (tiempo total > capacidad disponible).

    Args:
        pacientes (list): Lista de pacientes (usa la clave 'tiempo')
        doctores (list): Lista de doctores, define la capacidad del servicio
        simulaciones (int): Número de simulaciones a ejecutar

    Returns:
        dict: {
            "tiempo_promedio": float,
            "tiempo_min": float,
            "tiempo_max": float,
            "probabilidad_saturacion": float,
            "capacidad_horas": float,
            "simulaciones": int
        }
    """
    n_doctores = max(len(doctores), 1)
    # Capacidad de referencia: cada doctor puede cubrir 8 horas de jornada
    capacidad_horas = n_doctores * 8

    tiempos_totales = []

    for _ in range(simulaciones):
        tiempo_total = 0.0
        for p in pacientes:
            tiempo_base = p.get("tiempo", 2)
            variacion = random.gauss(tiempo_base, tiempo_base * 0.3)
            tiempo_total += max(variacion, 0.5)
        tiempos_totales.append(tiempo_total)

    tiempo_promedio = sum(tiempos_totales) / simulaciones
    saturaciones = sum(1 for t in tiempos_totales if t > capacidad_horas)
    probabilidad_saturacion = saturaciones / simulaciones

    return {
        "tiempo_promedio": tiempo_promedio,
        "tiempo_min": min(tiempos_totales),
        "tiempo_max": max(tiempos_totales),
        "probabilidad_saturacion": probabilidad_saturacion,
        "capacidad_horas": capacidad_horas,
        "simulaciones": simulaciones,
    }


def mostrar_simulacion(resultado):
    """Muestra los resultados de la simulación Monte Carlo"""
    print("\n🎲 SIMULACIÓN MONTE CARLO - Tiempos de Atención")
    print("=" * 50)
    print(f"🔁 Simulaciones ejecutadas: {resultado['simulaciones']:,}")
    print(f"⏱️  Tiempo promedio estimado: {resultado['tiempo_promedio']:.2f} horas")
    print(f"⬇️  Tiempo mínimo observado:  {resultado['tiempo_min']:.2f} horas")
    print(f"⬆️  Tiempo máximo observado:  {resultado['tiempo_max']:.2f} horas")
    print(f"🏥 Capacidad disponible:      {resultado['capacidad_horas']:.1f} horas")
    print(f"⚠️  Probabilidad de saturación: {resultado['probabilidad_saturacion']*100:.2f}%")
