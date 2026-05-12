import socket
import threading

# ============================================================
# PRUEBAS (comentadas, no afectan la ejecución normal):
# Verificar conexión al servidor antes de iniciar:
#   import socket
#   s = socket.socket()
#   resultado = s.connect_ex(('127.0.0.1', 9999))
#   print("Servidor disponible" if resultado == 0 else "Servidor no disponible")
#   s.close()
# ============================================================

HOST = '127.0.0.1'
PORT = 9999


def recibir_mensajes(cliente):
    """Hilo que escucha mensajes del servidor continuamente."""
    while True:
        try:
            mensaje = cliente.recv(1024).decode('utf-8')
            if not mensaje:
                break
            print(f"\n{mensaje}")
            print("Tú: ", end='', flush=True)
        except (ConnectionResetError, OSError):
            print("\n[INFO] Conexión con el soporte cerrada.")
            break


def iniciar_cliente():
    """Conecta al servidor y permite el intercambio de mensajes."""
    nickname = input("Ingresa tu NickName: ").strip()
    if not nickname:
        nickname = "Usuario"

    try:
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente.connect((HOST, PORT))

        # Enviar nickname al servidor
        cliente.send(nickname.encode('utf-8'))

        # Hilo para recibir mensajes del soporte
        hilo = threading.Thread(target=recibir_mensajes, args=(cliente,), daemon=True)
        hilo.start()

        print(f"\n[CHAT] Conectado al soporte. Escribe 'salir' para terminar.\n")

        while True:
            mensaje = input("Tú: ").strip()
            if not mensaje:
                continue
            cliente.send(mensaje.encode('utf-8'))
            if mensaje.lower() == 'salir':
                print("[INFO] Cerrando sesión de soporte.")
                break

    except ConnectionRefusedError:
        print("[INFO] El soporte no se encuentra activo en este momento. Intente más tarde.")
    except OSError as e:
        print(f"[ERROR] Problema de conexión: {e}")
    finally:
        try:
            cliente.close()
        except Exception:
            pass


if __name__ == "__main__":
    iniciar_cliente()
