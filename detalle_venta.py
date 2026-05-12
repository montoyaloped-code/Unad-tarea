class DetalleVenta:
    def __init__(self, producto, cantidad):
        self.__producto = producto
        self.__cantidad = cantidad
        self.__subtotal = producto.get_precio() * cantidad

    # Getters
    def get_producto(self):
        return self.__producto

    def get_cantidad(self):
        return self.__cantidad

    def get_subtotal(self):
        return self.__subtotal

    # Setters
    def set_cantidad(self, cantidad):
        if cantidad > 0:
            self.__cantidad = cantidad
            self.__subtotal = self.__producto.get_precio() * cantidad
        else:
            print("La cantidad debe ser mayor a 0.")

    def __str__(self):
        return f"{self.__producto.get_nombre()} x{self.__cantidad} = ${self.__subtotal:.2f}"


# ============================================================
# PRUEBAS
# from producto import Producto
# p = Producto(1, "Camisa", 25000, 10)
# d = DetalleVenta(p, 3)
# print(d)                          # Camisa x3 = $75000.00
# print(d.get_subtotal())           # 75000
# ============================================================
