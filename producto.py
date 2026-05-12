class Producto:
    def __init__(self, id_producto, nombre, precio, stock):
        self.__id_producto = id_producto
        self.__nombre = nombre
        self.__precio = precio
        self.__stock = stock

    # Getters
    def get_id_producto(self):
        return self.__id_producto

    def get_nombre(self):
        return self.__nombre

    def get_precio(self):
        return self.__precio

    def get_stock(self):
        return self.__stock

    # Setters
    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_precio(self, precio):
        if precio >= 0:
            self.__precio = precio
        else:
            print("El precio no puede ser negativo.")

    def set_stock(self, stock):
        if stock >= 0:
            self.__stock = stock
        else:
            print("El stock no puede ser negativo.")

    def reducir_stock(self, cantidad):
        if cantidad <= self.__stock:
            self.__stock -= cantidad
            return True
        else:
            print("Stock insuficiente.")
            return False

    def __str__(self):
        return f"[{self.__id_producto}] {self.__nombre} - ${self.__precio:.2f} (Stock: {self.__stock})"


# ============================================================
# PRUEBAS
# p = Producto(1, "Camisa", 25000, 10)
# print(p)                          # [1] Camisa - $25000.00 (Stock: 10)
# p.set_precio(30000)
# print(p.get_precio())             # 30000
# p.reducir_stock(3)
# print(p.get_stock())              # 7
# p.reducir_stock(100)              # Stock insuficiente.
# ============================================================
