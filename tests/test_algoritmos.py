"""
PRUEBAS UNITARIAS - MediOptimizer
Ejecutar con:  python -m unittest discover -v
(desde la carpeta raíz del proyecto)
"""

import unittest
import sys
import os

# Permite ejecutar el archivo directamente sin instalar el paquete
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from algoritmos.recursivo import triaje_recursivo
from algoritmos.divide_venceras import ordenar_por_prioridad
from algoritmos.voraces import asignar_doctores_voraz
from algoritmos.dinamica import distribuir_recursos
from algoritmos.backtracking import asignar_turnos
from algoritmos.busqueda import busqueda_binaria, busqueda_lineal
from algoritmos.probabilistico import simulacion_montecarlo
from algoritmos.paralelos import procesar_red_hospitales
from utils.generador_datos import generar_red_hospitales


PACIENTES_PRUEBA = [
    {"id": 1, "nombre": "A", "especialidad": "Cardiología", "gravedad": 9, "tiempo": 3},
    {"id": 2, "nombre": "B", "especialidad": "Pediatría", "gravedad": 3, "tiempo": 1},
    {"id": 3, "nombre": "C", "especialidad": "Traumatología", "gravedad": 6, "tiempo": 2},
]

DOCTORES_PRUEBA = [
    {"id": 1, "nombre": "Dr. X", "especialidad": "Cardiología", "disponible": True},
    {"id": 2, "nombre": "Dr. Y", "especialidad": "Pediatría", "disponible": True},
]


class TestRecursion(unittest.TestCase):
    def test_clasifica_por_gravedad(self):
        niveles = triaje_recursivo(PACIENTES_PRUEBA)
        self.assertEqual(len(niveles["CRÍTICO"]), 1)   # gravedad 9
        self.assertEqual(len(niveles["URGENTE"]), 1)   # gravedad 6
        self.assertEqual(len(niveles["LEVE"]), 1)      # gravedad 3

    def test_lista_vacia(self):
        niveles = triaje_recursivo([])
        self.assertEqual(niveles, {"CRÍTICO": [], "URGENTE": [], "LEVE": []})


class TestDivideYVenceras(unittest.TestCase):
    def test_orden_descendente_por_gravedad(self):
        ordenados = ordenar_por_prioridad(PACIENTES_PRUEBA)
        gravedades = [p["gravedad"] for p in ordenados]
        self.assertEqual(gravedades, sorted(gravedades, reverse=True))

    def test_no_modifica_original(self):
        original = list(PACIENTES_PRUEBA)
        ordenar_por_prioridad(PACIENTES_PRUEBA)
        self.assertEqual(original, PACIENTES_PRUEBA)


class TestVoraz(unittest.TestCase):
    def test_asigna_al_mas_grave_primero(self):
        doctores = [dict(d) for d in DOCTORES_PRUEBA]
        asignaciones, sin_atender = asignar_doctores_voraz(PACIENTES_PRUEBA, doctores)
        self.assertGreaterEqual(len(asignaciones), 1)
        # El primer asignado debe ser el paciente más grave que tenga match de especialidad
        gravedades_asignadas = [a["paciente"]["gravedad"] for a in asignaciones]
        self.assertEqual(gravedades_asignadas[0], max(gravedades_asignadas))


class TestProgramacionDinamica(unittest.TestCase):
    def test_no_excede_presupuesto(self):
        recursos = [
            {"nombre": "R1", "costo": 5, "beneficio": 90},
            {"nombre": "R2", "costo": 3, "beneficio": 60},
            {"nombre": "R3", "costo": 4, "beneficio": 80},
        ]
        beneficio, seleccionados = distribuir_recursos(8, recursos)
        costo_total = sum(r["costo"] for r in seleccionados)
        self.assertLessEqual(costo_total, 8)
        self.assertGreater(beneficio, 0)


class TestBacktracking(unittest.TestCase):
    def test_sin_conflictos_de_dia(self):
        dias = ["Lunes", "Martes"]
        turnos = ["Mañana", "Tarde"]
        horario = asignar_turnos(DOCTORES_PRUEBA, dias, turnos)
        self.assertIsNotNone(horario)
        # Ningún doctor debe repetirse el mismo día
        for dia in dias:
            doctores_del_dia = [
                horario[(dia, turno)]["id"] for turno in turnos if (dia, turno) in horario
            ]
            self.assertEqual(len(doctores_del_dia), len(set(doctores_del_dia)))


class TestBusquedaBinaria(unittest.TestCase):
    def test_encuentra_paciente_existente(self):
        encontrado = busqueda_binaria(PACIENTES_PRUEBA, 2)
        self.assertIsNotNone(encontrado)
        self.assertEqual(encontrado["nombre"], "B")

    def test_no_encuentra_id_inexistente(self):
        self.assertIsNone(busqueda_binaria(PACIENTES_PRUEBA, 999))

    def test_coincide_con_busqueda_lineal(self):
        for pid in [1, 2, 3, 999]:
            self.assertEqual(
                busqueda_binaria(PACIENTES_PRUEBA, pid),
                busqueda_lineal(PACIENTES_PRUEBA, pid),
            )


class TestMonteCarlo(unittest.TestCase):
    def test_resultado_tiene_campos_esperados(self):
        resultado = simulacion_montecarlo(PACIENTES_PRUEBA, DOCTORES_PRUEBA, simulaciones=500)
        self.assertIn("tiempo_promedio", resultado)
        self.assertIn("probabilidad_saturacion", resultado)
        self.assertGreaterEqual(resultado["probabilidad_saturacion"], 0)
        self.assertLessEqual(resultado["probabilidad_saturacion"], 1)


class TestParalelismo(unittest.TestCase):
    def test_procesa_red_de_hospitales(self):
        hospitales = generar_red_hospitales(n_hospitales=2, pacientes_por_hospital=4, doctores_por_hospital=2)
        resultados = procesar_red_hospitales(hospitales)
        self.assertEqual(len(resultados), 2)
        for r in resultados:
            self.assertIn("hospital", r)
            self.assertIn("atendidos", r)
            self.assertIn("total", r)


if __name__ == "__main__":
    unittest.main(verbosity=2)
