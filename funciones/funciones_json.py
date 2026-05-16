import json

#Función para leer los productos (crea una lista de los productos, pasandola de json a python)
def leer_productos():
    with open("data/productos.json", "r") as archivo:
        productos = json.load(archivo)
    return productos

#Función para guardar cambios
def guardar_productos(productos):
    with open("data/productos.json", "w") as archivo:
        json.dump(productos, archivo)

#Función para leer las ventas
def leer_ventas():
    with open("data/ventas.json", "r") as archivo:
        ventas = json.load(archivo)
    return ventas

#Función para guardar las ventas
def guardar_ventas(ventas):
    with open("data/ventas.json", "w") as archivo:
        json.dump(ventas, archivo)