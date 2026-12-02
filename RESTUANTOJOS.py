# Gestión interactiva de menú y promociones - Restaurante Restuantojos

def leer_texto_no_vacio(mensaje: str) -> str:
    """Solicita un texto por consola y valida que no quede vacío."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Error: este campo no puede estar vacío. Intenta de nuevo.")


def leer_numero_positivo(mensaje: str, permitir_cero: bool = False) -> float:
    """Solicita un número flotante válido y comprueba que sea positivo (o >= 0)."""
    while True:
        entrada = input(mensaje).strip().replace(",", ".")
        try:
            numero = float(entrada)
            if permitir_cero and numero >= 0:
                return numero
            if not permitir_cero and numero > 0:
                return numero
            limite_texto = "mayor o igual a 0" if permitir_cero else "mayor que 0"
            print(f"Error: el valor debe ser {limite_texto}.")
        except ValueError:
            print("Error: ingresa un número válido (ejemplo: 18000 o 25000.5).")


def leer_entero_en_rango(mensaje: str, minimo: int, maximo: int) -> int:
    """Solicita un número entero dentro de un rango inclusivo [minimo, maximo]."""
    while True:
        entrada = input(mensaje).strip()
        try:
            valor = int(entrada)
            if minimo <= valor <= maximo:
                return valor
            print(f"Error: ingresa un número entero entre {minimo} y {maximo}.")
        except ValueError:
            print(f"Error: ingresa un número entero válido entre {minimo} y {maximo}.")


def buscar_indices_por_nombre(menu: list, termino: str) -> list:
    """Retorna los índices de los productos cuyo nombre contiene el término buscado."""
    termino_limpio = termino.strip().lower()
    return [i for i, prod in enumerate(menu) if termino_limpio in prod[0].lower()]


def calcular_precio_final(
    precio_base: float,
    categoria: str,
    categoria_objetivo: str,
    umbral_precio: float,
    descuento: float = 0.15,
) -> float:
    """
    Calcula el precio final aplicando el descuento (15% por defecto) solo si
    la categoría coincide con la categoría objetivo y el precio base es mayor al umbral.
    """
    misma_categoria = categoria.strip().lower() == categoria_objetivo.strip().lower()
    supera_umbral = precio_base > umbral_precio

    if misma_categoria and supera_umbral:
        precio_final = precio_base * (1 - descuento)
    else:
        precio_final = precio_base

    return round(precio_final, 2)


def mostrar_menu_promocion(
    menu: list,
    categoria_objetivo: str,
    umbral_precio: float,
    descuento: float = 0.15,
) -> None:
    """Muestra todos los productos del menú junto con su precio base y precio final."""
    if not menu:
        print("\nEl menú está vacío actualmente.")
        return

    print("\n" + "=" * 84)
    print(f"RESTUANTOJOS - MENÚ Y PROMOCIÓN ({int(descuento * 100)}% DTO)")
    print(f"Categoría objetivo: {categoria_objetivo} | Umbral precio base: > ${umbral_precio:,.2f}")
    print("=" * 84)
    print(f"{'Producto':<26} {'Categoría':<20} {'Base':>11} {'Final':>11} {'Promo':>12}")
    print("-" * 84)

    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(
            precio_base=precio_base,
            categoria=categoria,
            categoria_objetivo=categoria_objetivo,
            umbral_precio=umbral_precio,
            descuento=descuento,
        )

        aplico_promo = "SÍ (-15%)" if precio_final < precio_base else "NO"
        print(
            f"{nombre:<26} {categoria:<20} "
            f"${precio_base:>10,.0f} ${precio_final:>10,.0f} {aplico_promo:>12}"
        )

    print("=" * 84)


def agregar_producto(menu: list) -> None:
    """Agrega un nuevo producto [nombre, categoría, precio_base] a la matriz del menú."""
    print("\n--- Ingresar nuevo producto ---")
    nombre = leer_texto_no_vacio("Nombre del producto: ")
    categoria = leer_texto_no_vacio("Categoría: ")
    precio_base = leer_numero_positivo("Precio base: ")

    menu.append([nombre, categoria, precio_base])
    print(f"Producto '{nombre}' agregado correctamente a la categoría '{categoria}'.")


def consultar_producto(
    menu: list,
    categoria_objetivo: str,
    umbral_precio: float,
    descuento: float = 0.15,
) -> None:
    """Busca productos por nombre y muestra su detalle de precio con o sin promoción."""
    if not menu:
        print("\nNo hay productos registrados para consultar.")
        return

    termino = leer_texto_no_vacio("\nNombre o palabra clave a consultar: ")
    indices = buscar_indices_por_nombre(menu, termino)

    if not indices:
        print(f"No se encontraron productos que coincidan con '{termino}'.")
        return

    print(f"\nSe encontraron {len(indices)} coincidencia(s):")
    for idx in indices:
        nombre, categoria, precio_base = menu[idx][0], menu[idx][1], menu[idx][2]
        precio_final = calcular_precio_final(
            precio_base=precio_base,
            categoria=categoria,
            categoria_objetivo=categoria_objetivo,
            umbral_precio=umbral_precio,
            descuento=descuento,
        )
        estado = "Promoción aplicada (15% dto.)" if precio_final < precio_base else "Sin promoción"
        print(
            f"- {nombre} | Categoría: {categoria} | "
            f"Precio base: ${precio_base:,.2f} | Precio final: ${precio_final:,.2f} | {estado}"
        )


def editar_precio_producto(menu: list) -> None:
    """Permite seleccionar un producto por búsqueda y actualizar su precio base en la matriz."""
    if not menu:
        print("\nNo hay productos en el menú para editar.")
        return

    print("\n--- Editar precio base de un producto ---")
    termino = leer_texto_no_vacio("Nombre o palabra clave del producto a editar: ")
    indices = buscar_indices_por_nombre(menu, termino)

    if not indices:
        print(f"No se encontraron productos que coincidan con '{termino}'.")
        return

    print("\nProductos encontrados:")
    for pos, idx_real in enumerate(indices, start=1):
        nombre, categoria, precio_actual = menu[idx_real]
        print(f"{pos}. {nombre} ({categoria}) - Precio base actual: ${precio_actual:,.2f}")

    seleccion = leer_entero_en_rango(
        f"Selecciona el número del producto a editar (1-{len(indices)}): ",
        1,
        len(indices),
    )
    indice_matriz = indices[seleccion - 1]
    nuevo_precio = leer_numero_positivo("Nuevo precio base (mayor que 0): ", permitir_cero=False)

    precio_anterior = menu[indice_matriz][2]
    menu[indice_matriz][2] = nuevo_precio
    print(
        f"Precio de '{menu[indice_matriz][0]}' actualizado: "
        f"${precio_anterior:,.2f} -> ${nuevo_precio:,.2f}."
    )


def eliminar_producto(menu: list) -> None:
    """Permite seleccionar un producto por búsqueda y eliminarlo de la matriz del menú."""
    if not menu:
        print("\nNo hay productos en el menú para eliminar.")
        return

    print("\n--- Eliminar producto del menú ---")
    termino = leer_texto_no_vacio("Nombre o palabra clave del producto a eliminar: ")
    indices = buscar_indices_por_nombre(menu, termino)

    if not indices:
        print(f"No se encontraron productos que coincidan con '{termino}'.")
        return

    print("\nProductos encontrados:")
    for pos, idx_real in enumerate(indices, start=1):
        nombre, categoria, precio_base = menu[idx_real]
        print(f"{pos}. {nombre} ({categoria}) - Precio base: ${precio_base:,.2f}")

    seleccion = leer_entero_en_rango(
        f"Selecciona el número del producto a eliminar (1-{len(indices)}): ",
        1,
        len(indices),
    )
    indice_matriz = indices[seleccion - 1]
    confirmacion = input(
        f"¿Confirmas eliminar '{menu[indice_matriz][0]}' del menú? (s/n): "
    ).strip().lower()

    if confirmacion == "s":
        eliminado = menu.pop(indice_matriz)
        print(f"Producto '{eliminado[0]}' eliminado correctamente de la matriz.")
    else:
        print("Eliminación cancelada.")


def configurar_promocion(categoria_actual: str, umbral_actual: float) -> tuple:
    """Permite actualizar la categoría objetivo y el umbral mínimo de precio base."""
    print("\n--- Configurar reglas de promoción ---")
    print(f"Configuración actual -> Categoría: '{categoria_actual}' | Umbral: > ${umbral_actual:,.2f}")
    nueva_categoria = leer_texto_no_vacio("Nueva categoría objetivo: ")
    nuevo_umbral = leer_numero_positivo("Nuevo umbral de precio base (mayor que 0): ", permitir_cero=False)
    print("Reglas de promoción actualizadas correctamente.")
    return nueva_categoria, nuevo_umbral


def crear_menu_inicial() -> list:
    """Retorna la matriz inicial de productos de Restantojos."""
    return [
        ["Empanada de carne", "Empanadas", 3500],
        ["Empanada de pollo", "Empanadas", 3500],
        ["Empanada de arroz y huevo", "Empanadas", 3200],
        ["Empanada mixta", "Empanadas", 4000],
        ["Arepa de cuajada", "Amasijos y entradas", 6500],
        ["Hamburguesa", "Comidas rápidas", 18000],
        ["Pizza", "Comidas rápidas", 16000],
        ["Mazorcada", "Comidas rápidas", 19500],
        ["Salchipapa", "Comidas rápidas", 14000],
        ["Bandeja corriente", "Corrientes", 15000],
        ["Mojarra", "Platos especiales", 28000],
        ["Arroz con pollo", "Platos especiales", 22000],
        ["Pescado", "Platos especiales", 26000],
        ["Churrasco", "Platos especiales", 34000],
    ]


def main() -> None:
    menu_restantojos = crear_menu_inicial()
    categoria_objetivo = "Platos especiales"
    umbral_precio = 25000.0
    porcentaje_descuento = 0.15

    while True:
        print("\n=== RESTUANTOJOS - SISTEMA DE MENÚ Y PROMOCIONES ===")
        print("1. Ver menú completo y precios con promoción")
        print("2. Ingresar nuevo producto")
        print("3. Consultar producto por nombre")
        print("4. Editar precio de un producto")
        print("5. Eliminar producto del menú")
        print("6. Cambiar categoría objetivo y umbral de precio")
        print("7. Salir")

        opcion = input("Selecciona una opción (1-7): ").strip()

        if opcion == "1":
            mostrar_menu_promocion(
                menu=menu_restantojos,
                categoria_objetivo=categoria_objetivo,
                umbral_precio=umbral_precio,
                descuento=porcentaje_descuento,
            )
        elif opcion == "2":
            agregar_producto(menu=menu_restantojos)
        elif opcion == "3":
            consultar_producto(
                menu=menu_restantojos,
                categoria_objetivo=categoria_objetivo,
                umbral_precio=umbral_precio,
                descuento=porcentaje_descuento,
            )
        elif opcion == "4":
            editar_precio_producto(menu=menu_restantojos)
        elif opcion == "5":
            eliminar_producto(menu=menu_restantojos)
        elif opcion == "6":
            categoria_objetivo, umbral_precio = configurar_promocion(
                categoria_actual=categoria_objetivo,
                umbral_actual=umbral_precio,
            )
        elif opcion == "7":
            print("Saliendo del sistema de Restantojos. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Por favor elige un número del 1 al 7.")


if __name__ == "__main__":
    main()