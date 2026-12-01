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
    