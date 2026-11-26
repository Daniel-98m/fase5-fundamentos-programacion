#====================================================
# Nombre del estudiante: Omar Daniel Molina Borda
# Grupo: 213022_905
# Programa: Ingeniería de Sistemas
# Código Fuente: autoría propia
# Actividad: Fase 5 - Evaluación Final POA - Problema 3
#====================================================

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Calcula la cantidad exacta a pedir para un artículo según su stock.
    """
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0
    return cantidad_pedir


def generar_informe_inventario(matriz_inventario):
    """
    Recorre la matriz de inventario y muestra el informe de reabastecimiento.
    """
    print("=" * 55)
    print("INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 55)

    for articulo in matriz_inventario:
        # Desempaquetamos los datos de cada fila según el formato requerido:
        # [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        # Llamamos a la función modular para aplicar la lógica de negocio
        cantidad_solicitar = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print(f"Artículo: {nombre} (Cód: {codigo}) -> Cantidad a solicitar: {cantidad_solicitar} unidades")

    print("=" * 55)


# --- BLOQUE PRINCIPAL ---
if __name__ == "__main__":
    # Matriz inicial con al menos 5 artículos
    # Formato: [Código, Nombre, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-01", "Teclado Mecánico", 8, 15],
        ["ART-02", "Mouse Inalámbrico", 25, 20],
        ["ART-03", "Monitor 24 Pulgadas", 5, 10],
        ["ART-04", "Cable HDMI 2m", 30, 30],
        ["ART-05", "Diadema USB", 4, 12]
    ]

    # Ejecución del informe
    generar_informe_inventario(inventario)