def registrar_producto(inventario):
    print("\n--- REGISTRAR PRODUCTO ---")

    codigo = input("Ingrese el código: ")
    nombre = input("Ingrese el nombre: ")
    categoria = input("Ingrese la categoría: ")
    precio_compra = float(input("Ingrese el precio de compra: "))
    precio_venta = float(input("Ingrese el precio de venta: "))
    stock = int(input("Ingrese la cantidad de stock: "))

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


