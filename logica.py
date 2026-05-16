#Funciones importadas de fucniones_producto utilizadas
from funciones.funciones_producto import buscar_producto_por_id
from funciones.funciones_producto import agregar_producto
from funciones.funciones_producto import actualizar_stock
from funciones.funciones_producto import eliminar_producto
from funciones.funciones_producto import vender_producto
from funciones.funciones_producto import mostrar_ventas

#PARTE DE MANEJO DE STOCK

print("SISTEMA DE STOCK Y VENTAS")

#Menú

while True:
    print("1. Buscar producto")
    print("2. Agregar producto")
    print("3. Actualizar stock")
    print("4. Eliminar producto")
    print("5. Vender producto")
    print("6. Mostrar ventas")
    print("7. Salir")
    
    opcion = input("Seleccione una opción: ")
    if opcion == "1":
        try:
            id_buscar = int(input("Ingrese ID del producto: "))
            producto = buscar_producto_por_id(id_buscar)
            if producto:
                print("Producto encontrado")
                print(f"Nombre: {producto['nombre']}")
                print(f"Precio: ${producto['precio']}")
                print(f"Stock: {producto['stock']}")
            else:
                        print("Producto no encontrado")
        except ValueError:
            print("Debe ingresar un número válido")

    elif opcion == "2":
        try:
            nombre = input("Ingrese nombre: ")
            precio = float(input("Ingrese precio: "))
            stock = int(input("Ingrese stock: "))
            agregar_producto(nombre, precio, stock)
            print("Producto agregado correctamente")
        except ValueError:
            print("Precio o stock inválido")

    elif opcion == "3":
        try:
            id_producto = int(input("Ingrese ID del producto: "))
            nuevo_stock = int(input("Ingrese nuevo stock: "))
            actualizado = actualizar_stock(id_producto, nuevo_stock)
            if actualizado:
                print("Stock actualizado correctamente")
            else:
                print("Producto no encontrado")
        except ValueError:
            print("Debe ingresar números válidos")

    elif opcion == "4":
        try:
            id_producto = int(input("Ingrese ID del producto a eliminar: "))
            eliminar_producto(id_producto)
            print("Producto eliminado")
        except ValueError:
            print("Debe ingresar números válidos")

    #PARTE DE VENTAS
    
    elif opcion == "5":
        try:
            id_producto = int(input("Ingrese ID del producto: "))
            cantidad = int(input("Ingrese cantidad vendida: "))
            vender_producto(id_producto, cantidad)
        except ValueError:
            print("Debe ingresar números válidos")

    elif opcion == "6":
        mostrar_ventas()

    elif opcion == "7":
        print("Programa finalizado")
        break

    else:
        print("Opción inválida")