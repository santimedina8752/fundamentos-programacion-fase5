# ===================================================
# UNAD - Fundamentos de Programación (Código: 213022)
# Fase 5 - Evaluación Final POA
# Problema Seleccionado: Problema 3 (Inventario)
# Estudiante: Santiago Medina López
# Grupo 2204
# ===================================================

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un artículo.
    Si el stock actual es menor que el mínimo, la cantidad a pedir
    es la diferencia; de lo contrario, es 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_informe_reabastecimiento(matriz_inventario):
    """
    Recorre la matriz de inventario y muestra la lista de artículos
    junto con la cantidad exacta a solicitar.
    """
    print("=" * 55)
    print("      INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 55)

    for articulo in matriz_inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"Artículo: {nombre:<25} | Cantidad a pedir: {cantidad_pedir}")

    print("=" * 55)


def main():
    # Matriz de inventario con 6 artículos:
    # [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    matriz_inventario = [
        ["ART-001", "Sensor Inductivo", 4, 10],
        ["ART-002", "Válvula 5/2", 15, 8],
        ["ART-003", "Cilindro Doble Efecto", 2, 5],
        ["ART-004", "Conector Rápido 6mm", 25, 20],
        ["ART-005", "Relé de Control 24V", 1, 6],
        ["ART-006", "Fusible 10A", 12, 12]
    ]

    mostrar_informe_reabastecimiento(matriz_inventario)


if __name__ == "__main__":
    main()
