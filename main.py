# 1. CREACIÓN DE LA MATRIZ (Mínimo 6 productos, diferentes categorías)
# Formato: [Nombre del producto, Categoría, Precio base]
menu = [
    ["Hamburguesa Clásica", "Comidas", 25000],
    ["Pizza Pepperoni", "Comidas", 32000],
    ["Ensalada César", "Entradas", 14000],
    ["Limonada Natural", "Bebidas", 8000],
    ["Cerveza Artesanal", "Bebidas", 18000],
    ["Helado de Vainilla", "Postres", 12000],
    ["Pastel de Chocolate", "Postres", 16000]
]

# 2. DEFINICIÓN DE LA FUNCIÓN PARA CALCULAR EL PRECIO FINAL
def calcular_precio_final(categoria_producto, precio_base, categoria_objetivo, umbral, descuento=0.15):
    """
    Calcula el precio final de un producto aplicando un descuento
    si cumple con la categoría objetivo y supera el umbral de precio.
    """
    # Lógica de negocio: Aplicar descuento si cumple AMBAS condiciones
    if categoria_producto == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base - (precio_base * descuento)
        return precio_final
    else:
        # Mantener el precio base si no se cumplen las condiciones
        return precio_base

# 3. PARÁMETROS DE LA PROMOCIÓN (Previamente definidos)
CATEGORIA_OBJETIVO = "Bebidas"
UMBRAL_PRECIO = 15000 # El precio base debe ser mayor a 15000
PORCENTAJE_DESCUENTO = 0.15

# 4. SALIDA DE DATOS (Recorrer la matriz y mostrar resultados)
print("=" * 60)
print(f" MENÚ DEL RESTAURANTE - PROMOCIÓN: 15% en {CATEGORIA_OBJETIVO}")
print(f" (Aplica para precios base mayores a ${UMBRAL_PRECIO})")
print("=" * 60)

# Encabezados de la tabla
print(f"{'Producto':<25} | {'Precio Base':<15} | {'Precio Final':<15}")
print("-" * 60)

# Ciclo para recorrer la matriz
for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    # Llamado a la función
    precio_final = calcular_precio_final(categoria, precio_base, CATEGORIA_OBJETIVO, UMBRAL_PRECIO, PORCENTAJE_DESCUENTO)
    
    # Mostrar los resultados con formato de moneda
    print(f"{nombre:<25} | ${precio_base:<14,.0f} | ${precio_final:<14,.0f}")

print("=" * 60)
print("¡Promoción aplicada con éxito!")