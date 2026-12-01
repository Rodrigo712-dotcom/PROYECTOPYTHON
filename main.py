import productos

def mostrar_menu():
    print("\n======================================")
    print("    SISTEMA DE INVENTARIO Y VENTAS")
    print("======================================")
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("4. Modificar producto")
    print("5. Eliminar producto")
    print("6. Ordenar productos")
    print("7. Registrar venta")
    print("8. Historial de ventas")
    print("9. Reportes y estadisticas")
    print("10. Guardar informacion")
    print("0. Salir")
    print("======================================")

def solicitar_opcion():
    opcion = input("Seleccione una opción: ")

    while opcion not in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "0"]:
        opcion = input("Opción inválida, intente nuevamente: ")

    return opcion

def despedida():
    print("\n===================================================================")
    print(" Gracias por usar el sistema de inventario y ventas. ¡Hasta luego! ")
    print("===================================================================")

inventario = []
opcion = ""

while opcion != "0":

    mostrar_menu()
    opcion = solicitar_opcion()

    if opcion == "1":
        productos.registrar_producto(inventario)
        print(inventario)

    elif opcion == "2":
        print("Has seleccionado listar productos")

    elif opcion == "3":
        print("Has seleccionado buscar producto")

    elif opcion == "4":
        print("Has seleccionado modificar producto")

    elif opcion == "5":
        print("Has seleccionado eliminar producto")

    elif opcion == "6":
        print("Has seleccionado ordenar productos")

    elif opcion == "7":
        print("Has seleccionado registrar venta")

    elif opcion == "8":
        print("Has seleccionado historial de ventas")

    elif opcion == "9":
        print("Has seleccionado reportes y estadisticas")

    elif opcion == "10":
        print("Has seleccionado guardar informacion")

    elif opcion == "0":
        despedida()

