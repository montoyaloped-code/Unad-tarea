class Cliente:
    def __init__(self, id_cliente, nombre, correo, telefono):
        self.__id_cliente = id_cliente
        self.__nombre = nombre
        self.__correo = correo
        self.__telefono = telefono

    # Getters
    def get_id_cliente(self):
        return self.__id_cliente

    def get_nombre(self):
        return self.__nombre

    def get_correo(self):
        return self.__correo

    def get_telefono(self):
        return self.__telefono

    # Setters
    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_correo(self, correo):
        self.__correo = correo

    def set_telefono(self, telefono):
        self.__telefono = telefono

    def __str__(self):
        return f"[{self.__id_cliente}] {self.__nombre} | {self.__correo} | Tel: {self.__telefono}"


# ============================================================
# PRUEBAS
# c = Cliente(1, "Juan Pérez", "juan@email.com", "3001234567")
# print(c)                          # [1] Juan Pérez | juan@email.com | Tel: 3001234567
# c.set_telefono("3109876543")
# print(c.get_telefono())           # 3109876543
# ============================================================
