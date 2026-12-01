def registrar_producto(inventario):
    print("\n--- REGISTRAR PRODUCTO ---")

    codigo = input("Ingrese el código: ").strip().upper()

    while codigo == "" or buscar_indice(inventario, codigo) != -1:
        print("Código vacío o ya registrado.")
        codigo = input("Ingrese otro código: ").strip().upper()

    nombre = input("Ingrese el nombre: ")
    categoria = input("Ingrese la categoría: ")

    precio_compra = float(input("Ingrese el precio de compra: "))
    precio_venta = float(input("Ingrese el precio de venta: "))
    stock = int(input("Ingrese la cantidad de stock: "))

    if precio_compra <= 0 or precio_venta <= 0 or stock < 0:
        print("Los precios deben ser positivos y el stock no negativo.")
        return

    producto = [codigo, nombre, categoria, precio_compra, precio_venta, stock]

    inventario.append(producto)

    print("Producto registrado correctamente.")


def listar_productos(inventario):
    print("\n--- LISTADO DE PRODUCTOS ---")

    if len(inventario) == 0:
        print("No hay productos registrados.")
        return

    for producto in inventario:
        print("Código:", producto[0])
        print("Nombre:", producto[1])
        print("Categoría:", producto[2])
        print("Precio de compra:", producto[3])
        print("Precio de venta:", producto[4])
        print("Stock:", producto[5])
        print("--------------------------------")

    print("Total de productos:", len(inventario))

def buscar_indice(inventario, codigo):
    codigo = codigo.strip().upper()

    for i in range(len(inventario)):
        if inventario[i][0] == codigo:
            return i

    return -1


def modificar_producto(inventario):
    print("\n--- MODIFICAR PRODUCTO ---")

    codigo = input("Ingrese el código del producto: ")
    indice = buscar_indice(inventario, codigo)

    if indice == -1:
        print("Producto no encontrado.")
        return

    print("Producto encontrado:", inventario[indice][1])

    nombre = input("Ingrese el nuevo nombre: ")
    categoria = input("Ingrese la nueva categoría: ")
    precio_compra = float(input("Ingrese el nuevo precio de compra: "))
    precio_venta = float(input("Ingrese el nuevo precio de venta: "))
    stock = int(input("Ingrese el nuevo stock: "))

    if precio_compra <= 0 or precio_venta <= 0 or stock < 0:
        print("Los precios deben ser positivos y el stock no negativo.")
        return

    inventario[indice][1] = nombre
    inventario[indice][2] = categoria
    inventario[indice][3] = precio_compra
    inventario[indice][4] = precio_venta
    inventario[indice][5] = stock

    print("Producto modificado correctamente.")

def eliminar_producto(inventario):
    print("\n--- ELIMINAR PRODUCTO ---")

    codigo = input("Ingrese el código del producto: ")
    indice = buscar_indice(inventario, codigo)

    if indice == -1:
        print("Producto no encontrado.")
        return

    print("Producto encontrado:", inventario[indice][1])

    confirmacion = input("¿Desea eliminar el producto? (S/N): ").upper()

    if confirmacion == "S":
        inventario.pop(indice)
        print("Producto eliminado correctamente.")
    else:
        print("Eliminación cancelada.")

