def leer_opcion():
    opcion_valida = False
    while opcion_valida == False:
        try:
            opcion = int(input("Ingrese opción: "))
            if opcion >= 1 and opcion <= 6:
                opcion_valida = True
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")
    return opcion


def buscar_codigo(codigo, diccionario):
    codigo = codigo.upper()
    for clave in diccionario:
        if clave == codigo:
            return True
    return False


def unidades_categoria(categoria, prendas, bodega):
    categoria = categoria.lower()
    total = 0
    for codigo in prendas:
        if prendas[codigo][1].lower() == categoria:
            total = total + bodega[codigo][1]
    print("El total de unidades disponibles es:", total)


def busqueda_precio(p_min, p_max, prendas, bodega):
    resultados = []
    for codigo in bodega:
        precio = bodega[codigo][0]
        unidades = bodega[codigo][1]
        if precio >= p_min and precio <= p_max and unidades != 0:
            resultados.append(prendas[codigo][0] + "--" + codigo)

    cantidad = len(resultados)
    for i in range(cantidad - 1):
        for j in range(cantidad - 1 - i):
            if resultados[j] > resultados[j + 1]:
                temp = resultados[j]
                resultados[j] = resultados[j + 1]
                resultados[j + 1] = temp

    if cantidad == 0:
        print("No hay prendas en ese rango de precios.")
    else:
        print("Las prendas encontradas son:", resultados)


def actualizar_precio(codigo, nuevo_precio, bodega):
    codigo = codigo.upper()
    if buscar_codigo(codigo, bodega) == True:
        bodega[codigo][0] = nuevo_precio
        return True
    return False


def eliminar_prenda(codigo, prendas, bodega):
    codigo = codigo.upper()
    if buscar_codigo(codigo, prendas) == True:
        del prendas[codigo]
        del bodega[codigo]
        return True
    return False


def agregar_prenda(codigo, nombre, categoria, talla, color, material, es_unisex, precio, unidades, prendas, bodega):
    codigo = codigo.upper()
    if buscar_codigo(codigo, prendas) == True:
        return False
    prendas[codigo] = [nombre, categoria, talla, color, material, es_unisex]
    bodega[codigo] = [precio, unidades]
    return True


def validar_texto(dato):
    if dato.strip() == "":
        return False
    return True


def validar_codigo(codigo, prendas):
    if validar_texto(codigo) == False:
        return False
    if buscar_codigo(codigo, prendas) == True:
        return False
    return True


def validar_es_unisex(dato):
    if dato == "s" or dato == "n":
        return True
    return False


def validar_precio(precio):
    try:
        precio_num = int(precio)
    except ValueError:
        return False
    if precio_num > 0:
        return True
    return False


def validar_unidades(unidades):
    try:
        unidades_num = int(unidades)
    except ValueError:
        return False
    if unidades_num >= 0:
        return True
    return False


def main():
    prendas = {
        'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon', True],
        'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
        'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester', True],
        'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
        'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon', True],
        'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon', False]
    }

    bodega = {
        'S001': [7990, 12],
        'S002': [19990, 0],
        'S003': [29990, 3],
        'S004': [24990, 6],
        'S005': [17990, 8],
        'S006': [14990, 2]
    }

    opcion = 0
    while opcion != 6:
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Unidades por categoría")
        print("2. Búsqueda de prendas por rango de precio")
        print("3. Actualizar precio de prenda")
        print("4. Agregar prenda")
        print("5. Eliminar prenda")
        print("6. Salir")
        print("=====================================")

        opcion = leer_opcion()

        if opcion == 1:
            categoria = input("Ingrese categoría a consultar: ")
            unidades_categoria(categoria, prendas, bodega)

        elif opcion == 2:
            precios_validos = False
            while precios_validos == False:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                except ValueError:
                    print("Debe ingresar valores enteros")
                    continue
                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    precios_validos = True
                else:
                    print("Debe ingresar valores enteros")
            busqueda_precio(p_min, p_max, prendas, bodega)

        elif opcion == 3:
            respuesta = "s"
            while respuesta == "s":
                codigo = input("Ingrese código de la prenda: ")
                nuevo_precio = input("Ingrese nuevo precio: ")
                if validar_precio(nuevo_precio) == True:
                    nuevo_precio = int(nuevo_precio)
                    if actualizar_precio(codigo, nuevo_precio, bodega) == True:
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                else:
                    print("El precio debe ser un número entero mayor que cero")
                respuesta = input("¿Desea actualizar otro precio (s/n)?: ")

        elif opcion == 4:
            codigo = input("Ingrese código de la prenda: ")
            nombre = input("Ingrese nombre: ")
            categoria = input("Ingrese categoría: ")
            talla = input("Ingrese talla: ")
            color = input("Ingrese color: ")
            material = input("Ingrese material: ")
            es_unisex = input("¿Es unisex? (s/n): ")
            precio = input("Ingrese precio: ")
            unidades = input("Ingrese unidades: ")

            if validar_codigo(codigo, prendas) == False:
                print("El código no es válido o ya existe")
            elif validar_texto(nombre) == False:
                print("El nombre no puede estar vacío")
            elif validar_texto(categoria) == False:
                print("La categoría no puede estar vacía")
            elif validar_texto(talla) == False:
                print("La talla no puede estar vacía")
            elif validar_texto(color) == False:
                print("El color no puede estar vacío")
            elif validar_texto(material) == False:
                print("El material no puede estar vacío")
            elif validar_es_unisex(es_unisex) == False:
                print("Debe ingresar s o n")
            elif validar_precio(precio) == False:
                print("El precio debe ser un número entero mayor que cero")
            elif validar_unidades(unidades) == False:
                print("Las unidades deben ser un número entero mayor o igual a cero")
            else:
                precio = int(precio)
                unidades = int(unidades)
                es_unisex = es_unisex == "s"
                if agregar_prenda(codigo, nombre, categoria, talla, color, material, es_unisex, precio, unidades, prendas, bodega) == True:
                    print("Prenda agregada")
                else:
                    print("El código ya existe")

        elif opcion == 5:
            codigo = input("Ingrese código de la prenda: ")
            if eliminar_prenda(codigo, prendas, bodega) == True:
                print("Prenda eliminada")
            else:
                print("El código no existe")

    print("Programa finalizado.")


main()
