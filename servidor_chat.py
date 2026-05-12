import socket
import threading

# ============================================================
# PRUEBAS (ejecutar antes de lanzar el servidor):
# Verificar que el puerto 9999 no esté en uso:
#   import socket; s = socket.socket(); s.bind(('', 9999)); s.close(); print("Puerto libre")
# ============================================================

HOST = '127.0.0.1'
PORT = 9999

clientes = {}  # {conn: nickname}


def manejar_cliente(conn, addr):
    """Atiende a un cliente conectado en un hilo separado."""
    try:
        # Recibir nickname
        nickname = conn.recv(1024).decode('utf-8').strip()
        clientes[conn] = nickname
        print(f"[CONEXION] {nickname} conectado desde {addr}")
        bienvenida = f"[SOPORTE] Hola {nickname}, bienvenido al soporte. ¿En qué te puedo ayudar?"
        conn.send(bienvenida.encode('utf-8'))

        while True:
            mensaje = conn.recv(1024).decode('utf-8')
            if not mensaje or mensaje.lower() == 'salir':
                break
            print(f"[{nickname}]: {mensaje}")
            # El agente de soporte responde desde consola
            respuesta = input(f"Responder a {nickname}: ")
            conn.send(f"[SOPORTE]: {respuesta}".encode('utf-8'))

    except (ConnectionResetError, OSError):
        pass
    finally:
        print(f"[DESCONEXION] {clientes.get(conn, 'Desconocido')} se desconectó.")
        clientes.pop(conn, None)
        conn.close()


def iniciar_servidor():
    """Crea el socket del servidor y acepta conexiones entrantes."""
    try:
        servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind((HOST, PORT))
        servidor.listen(5)
        print(f"[SERVIDOR] Soporte activo en {HOST}:{PORT}. Esperando usuarios...")

        while True:
            conn, addr = servidor.accept()
            hilo = threading.Thread(target=manejar_cliente, args=(conn, addr), daemon=True)
            hilo.start()

    except OSError as e:
        print(f"[ERROR] No se pudo iniciar el servidor: {e}")
    except KeyboardInterrupt:
        print("\n[SERVIDOR] Servidor cerrado.")
    finally:
        servidor.close()


if __name__ == "__main__":
    iniciar_servidor()