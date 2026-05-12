from detalle_venta import DetalleVenta

class Venta:
    __contador = 0

    def __init__(self, cliente):
        Venta.__contador += 1
        self.__id_venta = Venta.__contador
        self.__cliente = cliente
        self.__detalles = []
        self.__total = 0

    # Getters
    def get_id_venta(self):
        return self.__id_venta

    def get_cliente(self):
        return self.__cliente

    def get_detalles(self):
        return self.__detalles

    def get_total(self):
        return self.__total

    # Setter cliente
    def set_cliente(self, cliente):
        self.__cliente = cliente

    def agregar_producto(self, producto, cantidad):
        if producto.reducir_stock(cantidad):
            detalle = DetalleVenta(producto, cantidad)
            self.__detalles.append(detalle)
            self.__total += detalle.get_subtotal()
            print(f"Producto agregado: {detalle}")
        else:
            print(f"No se pudo agregar {producto.get_nombre()}.")

    def mostrar_factura(self):
        print("=" * 40)
        print(f"VENTA #{self.__id_venta}")
        print(f"Cliente: {self.__cliente.get_nombre()}")
        print("-" * 40)
        for detalle in self.__detalles:
            print(f"  {detalle}")
        print("-" * 40)
        print(f"TOTAL: ${self.__total:.2f}")
        print("=" * 40)

    def __str__(self):
        return f"Venta #{self.__id_venta} - Cliente: {self.__cliente.get_nombre()} - Total: ${self.__total:.2f}"


# ============================================================
# PRUEBAS
# from producto import Producto
# from cliente import Cliente
# p1 = Producto(1, "Camisa", 25000, 10)
# p2 = Producto(2, "Pantalon", 50000, 5)
# c = Cliente(1, "Juan Pérez", "juan@email.com", "300")
# v = Venta(c)
# v.agregar_producto(p1, 2)         # Producto agregado: Camisa x2 = $50000.00
# v.agregar_producto(p2, 1)         # Producto agregado: Pantalon x1 = $50000.00
# v.mostrar_factura()               # Factura completa con total $100000.00
# ============================================================
