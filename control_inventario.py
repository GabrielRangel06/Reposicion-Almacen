
# ==============================================================================
# Universidad Nacional Abierta y a Distancia (UNAD)
# Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
# Curso: Fundamentos de Programación (Código: 213022)
# Estudiante: Gabriel Rangel Caricote
# Fase 5 - Evaluación Final POA
# Problema 3: Control de Inventario y Reabastecimiento de Artículos
# ==============================================================================


def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Calcula la cantidad de unidades que se deben solicitar.

    Si el stock actual es inferior al mínimo requerido, devuelve
    la diferencia entre ambos valores. De lo contrario, devuelve cero.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual

    return 0


def controlar_inventario():
    """
    Define la matriz de inventario, recorre sus registros y muestra
    la cantidad que se debe solicitar para cada artículo.
    """

    # Matriz de inventario
    # [Código, Nombre del artículo, Stock actual, Stock mínimo requerido]

    inventario = [
        ["ART-101", "Cuaderno A4", 12, 20],
        ["ART-102", "Bolígrafo Azul", 45, 30],
        ["ART-103", "Resaltador Amarillo", 5, 15],
        ["ART-104", "Carpeta de Archivo", 8, 8],
        ["ART-105", "Cinta Adhesiva", 2, 10]
    ]

    print("=" * 65)
    print("           INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 65)

    # Recorrer la matriz para evaluar cada artículo
    for articulo in inventario:

        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        # Calcular la cantidad necesaria para cada artículo
        cantidad_pedir = calcular_cantidad_a_pedir(
            stock_actual, stock_minimo
        )

        # Mostrar el nombre del artículo y la cantidad solicitada
        print(f"Artículo: {nombre}")
        print(f"Cantidad a solicitar: {cantidad_pedir} unidades")
        print("-" * 65)


# Punto de entrada del programa
if __name__ == "__main__":
    controlar_inventario()



