import threading
import subprocess
import sys
import os

from tienda import Tienda
from producto import Producto
from cliente import Cliente
from venta import Venta

def iniciar_soporte_servidor():
    try:
        proceso = subprocess.Popen(
            [sys.executable, os.path.join(os.path.dirname(__file__), 'servidor_chat.py')],
            creationflags=subprocess.CREATE_NEW_CONSOLE if sys.platform == 'win32' else 0
        )
        print(f"[SOPORTE] Servidor iniciado (PID {proceso.pid}).")
    except Exception as e:
        print(f"[ERROR] No se pudo iniciar el servidor de soporte: {e}")

def iniciar_soporte_cliente():
    hilo = threading.Thread(
        target=lambda: __import__('cliente_chat').iniciar_cliente(),
        daemon=True
    )
    hilo.start()
    hilo.join()

def menu_principal():
    tienda = Tienda("Tienda UNAD")   # Nombre profesional

    # Cargar datos de ejemplo solo la primera vez
    if not tienda.get_productos():
        tienda.agregar_producto(Producto(1, "Camisa", 25000, 10))
        tienda.agregar_producto(Producto(2, "Pantalon", 50000, 5))
        tienda.agregar_producto(Producto(3, "Zapatos", 80000, 8))
        tienda.agregar_cliente(Cliente(1, "Juan Perez", "juan@email.com", "3001234567"))
        tienda.agregar_cliente(Cliente(2, "Maria Lopez", "maria@email.com", "3109876543"))

    while True:
        print("\n=============================")
        print("  Tienda UNAD")
        print("=============================")
        print("1. Ver productos")
        print("2. Agregar producto")
        print("3. Ver clientes")
        print("4. Agregar cliente")
        print("5. Realizar venta")
        print("6. Ver ventas")
        print("7. Soporte en linea (chat)")
        print("8. Jugar Laberinto")      # ← NUEVO
        print("0. Salir")
        print("=============================")
        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            tienda.listar_productos()
        elif opcion == "2":
            print("\n-- Agregar Producto --")
            id_p = int(input("ID: "))
            nombre = input("Nombre: ")
            precio = float(input("Precio: "))
            stock = int(input("Stock: "))
            tienda.agregar_producto(Producto(id_p, nombre, precio, stock))
        elif opcion == "3":
            tienda.listar_clientes()
        elif opcion == "4":
            print("\n-- Agregar Cliente --")
            id_c = int(input("ID: "))
            nombre = input("Nombre: ")
            correo = input("Correo: ")
            tel = input("Telefono: ")
            tienda.agregar_cliente(Cliente(id_c, nombre, correo, tel))
        elif opcion == "5":
            print("\n-- Realizar Venta --")
            tienda.listar_clientes()
            id_c = int(input("ID del cliente: "))
            cliente = tienda.buscar_cliente(id_c)
            if not cliente:
                print("Cliente no encontrado.")
                continue
            venta = Venta(cliente)
            while True:
                tienda.listar_productos()
                id_p = input("ID del producto (0 para terminar): ")
                if id_p == "0":
                    break
                producto = tienda.buscar_producto(int(id_p))
                if not producto:
                    print("Producto no encontrado.")
                    continue
                cantidad = int(input("Cantidad: "))
                venta.agregar_producto(producto, cantidad)
            tienda.registrar_venta(venta)
            venta.mostrar_factura()
        elif opcion == "6":
            tienda.listar_ventas()
        elif opcion == "7":
            print("\n-- Soporte Tecnico Sincronico --")
            print("Esta funcion te conecta en tiempo real con soporte.")
            sub = input("¿Deseas [1] iniciar servidor o [2] conectarte como usuario? ")
            if sub == "1":
                iniciar_soporte_servidor()
            elif sub == "2":
                iniciar_soporte_cliente()
            else:
                print("Opcion no valida.")

        elif opcion == "8":
            print("\nIniciando juego de Laberinto...")
            try:
                import laberinto
                laberinto.jugar_laberinto()
            except Exception as e:
                print(f"Error al cargar el laberinto: {e}")
        elif opcion == "0":
            print("Gracias por usar Tienda UNAD. ¡Hasta pronto!")
            tienda.cerrar_bd()
            break
        else:
            print("Opcion no valida.")

if __name__ == "__main__":
    menu_principal()