from funciones.funciones_json import leer_productos
from funciones.funciones_json import guardar_productos
from funciones.funciones_json import leer_ventas
from funciones.funciones_json import guardar_ventas

#Función para buscar productor por id
def buscar_producto_por_id(id_buscar):
    productos = leer_productos()
    for producto in productos:
        if producto["id"] == id_buscar:
            return producto
    return None

#Función para agregar un producto
def agregar_producto(nombre, precio, stock):
    productos = leer_productos()
    nuevo_id = len(productos) + 1
    nuevo_producto = {"id": nuevo_id, "nombre": nombre, "precio": precio, "stock": stock}
    productos.append(nuevo_producto)
    guardar_productos(productos)

#Función para actualizar el stock
def actualizar_stock(id_producto, nuevo_stock):
    productos = leer_productos()
    for producto in productos:
        if producto["id"] == id_producto:
            producto["stock"] = nuevo_stock
            guardar_productos(productos)
            return True
    return False

#Función eliminar producto
def eliminar_producto(id_producto):
    productos = leer_productos()
    for producto in productos:
        if producto["id"] == id_producto:
            productos.remove(producto)
            guardar_productos(productos)

#PARTE DE VENTAS

#Función para registrar la venta
def registrar_venta(id_producto, cantidad, total):
    ventas = leer_ventas()
    nueva_venta = {
        "id_producto": id_producto,
        "cantidad": cantidad,
        "total": total}
    ventas.append(nueva_venta)
    guardar_ventas(ventas)

#Función para vender el producto
def vender_producto(id_producto, cantidad):
    productos = leer_productos()
    for producto in productos:
        if producto["id"] == id_producto:
            if producto["stock"] >= cantidad:
                producto["stock"] = producto["stock"] - cantidad
                guardar_productos(productos)
#En esta parte calculo el total de la venta y lo registro usando la función que cree antés
                total = producto["precio"] * cantidad
                registrar_venta(id_producto, cantidad, total)
                return f"Venta realizada - Total: ${total}"
            # La f sirve para poner variables dentro de un texto
            # es para mostrar el total de la venta en el mensaje
            else:
                print("Stock insuficiente")
    return "Producto no encontrado"

#Función para ver el historial de ventas
def mostrar_ventas():
    ventas = leer_ventas()
    for venta in ventas:
        print("----------------")
        print(f"Producto ID: {venta['id_producto']}")
        print(f"Cantidad: {venta['cantidad']}")
        print(f"Total: {venta['total']}")