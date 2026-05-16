import flet as ft

from funciones.funciones_producto import buscar_producto_por_id
from funciones.funciones_producto import agregar_producto
from funciones.funciones_producto import actualizar_stock
from funciones.funciones_producto import eliminar_producto
from funciones.funciones_producto import vender_producto

# CONFIGURACION VENTANA
def main(page: ft.Page):
    page.title = "Sistema de Stock"
    page.bgcolor = "white"
    page.window_width = 700
    page.window_height = 900
    page.scroll = "auto"

    # TITULO (WIDGETS/COMPONENTES)
    titulo = ft.Text(value="SISTEMA DE STOCK Y VENTAS", size=28, weight=ft.FontWeight.BOLD, color="blue")
    resultado = ft.Text(value="", size=18, color="blue") # Crea un texto vacio que va cambiando

    # BUSCAR PRODUCTO
    texto_buscar = ft.TextField(label="ID del producto", width=250, bgcolor="white")
    def buscar(e):
        try:
            id_buscar = int(texto_buscar.value)
            producto = buscar_producto_por_id(id_buscar)
            if producto:
                resultado.value = (
                    f"Producto encontrado "
                    f"Nombre: {producto['nombre']} "
                    f"Precio: ${producto['precio']} "
                    f"Stock: {producto['stock']}")
            else:
                resultado.value = "Producto no encontrado"
        except ValueError:
            resultado.value = "Debe ingresar un número válido"
        resultado.update()

    boton_buscar = ft.ElevatedButton("Buscar", on_click=buscar, bgcolor="blue", color="white")

    # AGREGAR PRODUCTO
    texto_nombre = ft.TextField(label="Nombre", width=250, bgcolor="white")
    texto_precio = ft.TextField(label="Precio", width=250, bgcolor="white")
    texto_stock = ft.TextField(label="Stock", width=250, bgcolor="white")
    def agregar(e):
        try:
            nombre = texto_nombre.value
            precio = float(texto_precio.value)
            stock = int(texto_stock.value)
            agregar_producto(nombre, precio, stock)
            resultado.value = "Producto agregado correctamente"
        except ValueError:
            resultado.value = "Precio o stock inválido"
        resultado.update()

    boton_agregar = ft.ElevatedButton("Agregar producto", on_click=agregar, bgcolor="blue" ,color="white")

    # ACTUALIZAR STOCK
    texto_id_stock = ft.TextField(label="ID producto", width=250, bgcolor="white")
    texto_nuevo_stock = ft.TextField(label="Nuevo stock", width=250, bgcolor="white")
    def actualizar(e):
        try:
            id_producto = int(texto_id_stock.value)
            nuevo_stock = int(texto_nuevo_stock.value)
            actualizado = actualizar_stock(id_producto, nuevo_stock)
            if actualizado:
                resultado.value = "Stock actualizado"
            else:
                resultado.value = "Producto no encontrado"
        except ValueError:
            resultado.value = "Ingrese números válidos"
        resultado.update()

    boton_actualizar = ft.ElevatedButton("Actualizar stock", on_click=actualizar, bgcolor="blue", color="white")

    # ELIMINAR PRODUCTO
    texto_eliminar = ft.TextField(label="ID producto a eliminar", width=250, bgcolor="white")
    def eliminar(e):
        try:
            id_producto = int(texto_eliminar.value)
            eliminar_producto(id_producto)
            resultado.value = "Producto eliminado"
        except ValueError:
            resultado.value = "Ingrese un número válido"
        resultado.update()

    boton_eliminar = ft.ElevatedButton("Eliminar producto", on_click=eliminar, bgcolor="blue", color="white")

    # VENDER PRODUCTO
    texto_id_venta = ft.TextField(label="ID producto", width=250, bgcolor="white")
    texto_cantidad = ft.TextField(label="Cantidad", width=250, bgcolor="white")
    def vender(e):
        try:
            id_producto = int(texto_id_venta.value)
            cantidad = int(texto_cantidad.value)
            vender_producto(id_producto, cantidad)
            resultado.value = resultado.value = vender_producto(id_producto, cantidad)
        except ValueError:
            resultado.value = "Ingrese números válidos"
        resultado.update()

    boton_vender = ft.ElevatedButton("Vender producto", on_click=vender, bgcolor="blue", color="white")

    # MONTAJE
    page.add(
    ft.Column(
        controls=[
            titulo,
            ft.Text("Buscar producto", size=20, weight=ft.FontWeight.BOLD),
            texto_buscar, boton_buscar,
            ft.Text("Agregar producto", size=20, weight=ft.FontWeight.BOLD),
            texto_nombre, texto_precio, texto_stock, boton_agregar,
            ft.Text("Actualizar stock", size=20, weight=ft.FontWeight.BOLD),
            texto_id_stock, texto_nuevo_stock, boton_actualizar,
            ft.Text("Eliminar producto", size=20, weight=ft.FontWeight.BOLD),
            texto_eliminar, boton_eliminar,
            ft.Text("Vender producto", size=20, weight=ft.FontWeight.BOLD),
            texto_id_venta, texto_cantidad, boton_vender,
            resultado],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER))
ft.app(target=main)