import sqlite3
from producto import Producto
from cliente import Cliente
from venta import Venta   # ← agregado

class Tienda:
    def __init__(self, nombre):
        self.__nombre = nombre
        self.__productos = []
        self.__clientes = []
        self.__ventas = []
        
        self.conn = sqlite3.connect('tienda.db')
        self.cursor = self.conn.cursor()
        self.crear_tablas()
        self.cargar_desde_bd()

    def crear_tablas(self):
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY,
            nombre TEXT,
            precio REAL,
            stock INTEGER
        )''')
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY,
            nombre TEXT,
            correo TEXT,
            telefono TEXT
        )''')
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS ventas (
            id INTEGER PRIMARY KEY,
            cliente_id INTEGER,
            total REAL,
            fecha TEXT DEFAULT CURRENT_TIMESTAMP
        )''')
        self.conn.commit()

    def cargar_desde_bd(self):
        # Productos
        self.cursor.execute("SELECT * FROM productos")
        for fila in self.cursor.fetchall():
            p = Producto(fila[0], fila[1], fila[2], fila[3])
            self.__productos.append(p)

        # Clientes
        self.cursor.execute("SELECT * FROM clientes")
        for fila in self.cursor.fetchall():
            c = Cliente(fila[0], fila[1], fila[2], fila[3])
            self.__clientes.append(c)

        # Ventas (ahora sí se cargan)
        self.cursor.execute("SELECT id, cliente_id, total FROM ventas ORDER BY id")
        for fila in self.cursor.fetchall():
            venta_id, cliente_id, total = fila
            cliente = self.buscar_cliente(cliente_id)
            if cliente:
                venta = Venta(cliente)                    # crea la venta
                venta._Venta__id_venta = venta_id         # fuerza el ID correcto
                venta._Venta__total = total               # fuerza el total correcto
                self.__ventas.append(venta)

    def guardar_producto(self, producto):
        self.cursor.execute("""INSERT OR REPLACE INTO productos (id, nombre, precio, stock)
                            VALUES (?, ?, ?, ?)""",
                            (producto.get_id_producto(), producto.get_nombre(),
                             producto.get_precio(), producto.get_stock()))
        self.conn.commit()

    def guardar_cliente(self, cliente):
        self.cursor.execute("""INSERT OR REPLACE INTO clientes (id, nombre, correo, telefono)
                            VALUES (?, ?, ?, ?)""",
                            (cliente.get_id_cliente(), cliente.get_nombre(),
                             cliente.get_correo(), cliente.get_telefono()))
        self.conn.commit()

    def guardar_venta(self, venta):
        self.cursor.execute("""INSERT OR REPLACE INTO ventas (id, cliente_id, total)
                            VALUES (?, ?, ?)""",
                            (venta.get_id_venta(), venta.get_cliente().get_id_cliente(), venta.get_total()))
        self.conn.commit()

    def cerrar_bd(self):
        self.conn.close()

    # ==================== MÉTODOS ORIGINALES (sin cambios) ====================
    def get_nombre(self):
        return self.__nombre

    def get_productos(self):
        return self.__productos

    def get_clientes(self):
        return self.__clientes

    def get_ventas(self):
        return self.__ventas

    def agregar_producto(self, producto):
        self.__productos.append(producto)
        self.guardar_producto(producto)
        print(f"Producto '{producto.get_nombre()}' agregado a la tienda.")

    def agregar_cliente(self, cliente):
        self.__clientes.append(cliente)
        self.guardar_cliente(cliente)
        print(f"Cliente '{cliente.get_nombre()}' registrado.")

    def registrar_venta(self, venta):
        self.__ventas.append(venta)
        self.guardar_venta(venta)
        print(f"Venta #{venta.get_id_venta()} registrada correctamente.")

    def buscar_producto(self, id_producto):
        for p in self.__productos:
            if p.get_id_producto() == id_producto:
                return p
        return None

    def buscar_cliente(self, id_cliente):
        for c in self.__clientes:
            if c.get_id_cliente() == id_cliente:
                return c
        return None

    def listar_productos(self):
        if not self.__productos:
            print("No hay productos registrados.")
        else:
            print(f"\n--- Productos de {self.__nombre} ---")
            for p in self.__productos:
                print(f"  {p}")

    def listar_clientes(self):
        if not self.__clientes:
            print("No hay clientes registrados.")
        else:
            print(f"\n--- Clientes de {self.__nombre} ---")
            for c in self.__clientes:
                print(f"  {c}")

    def listar_ventas(self):
        if not self.__ventas:
            print("No hay ventas registradas.")
        else:
            print(f"\n--- Ventas de {self.__nombre} ---")
            for v in self.__ventas:
                print(f"  {v}")

    def __str__(self):
        return f"Tienda: {self.__nombre} | Productos: {len(self.__productos)} | Clientes: {len(self.__clientes)} | Ventas: {len(self.__ventas)}"