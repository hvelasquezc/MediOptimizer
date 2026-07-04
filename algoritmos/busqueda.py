"""
BÚSQUEDA BINARIA - Localización de Pacientes
Encuentra un paciente por su ID en tiempo logarítmico, sobre una
lista previamente ordenada por ID.
Complejidad: O(log n)
"""


def busqueda_binaria(pacientes, id_buscado):
    """
    Busca un paciente por ID usando búsqueda binaria.

    IMPORTANTE: la lista debe estar ordenada por 'id' de forma
    ascendente. Esta función la ordena primero (no modifica la
    lista original) para garantizar resultados correctos.

    Args:
        pacientes (list): Lista de pacientes
        id_buscado (int): ID del paciente a localizar

    Returns:
        dict o None: El paciente encontrado, o None si no existe
    """
    lista_ordenada = sorted(pacientes, key=lambda p: p["id"])

    izquierda, derecha = 0, len(lista_ordenada) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        actual = lista_ordenada[medio]

        if actual["id"] == id_buscado:
            return actual
        elif actual["id"] < id_buscado:
            izquierda = medio + 1
        else:
            derecha = medio - 1

    return None


def busqueda_lineal(pacientes, id_buscado):
    """Búsqueda lineal de referencia, para comparar complejidad. O(n)"""
    for p in pacientes:
        if p["id"] == id_buscado:
            return p
    return None


def mostrar_busqueda(paciente, id_buscado):
    """Muestra el resultado de la búsqueda"""
    print("\n🔍 BÚSQUEDA BINARIA DE PACIENTE")
    print("=" * 50)
    if paciente:
        print(f"✅ Encontrado: ID {paciente['id']} | {paciente['nombre']:18} | "
              f"{paciente['especialidad']:14} | Gravedad: {paciente['gravedad']}/10")
    else:
        print(f"❌ No se encontró ningún paciente con ID {id_buscado}")
