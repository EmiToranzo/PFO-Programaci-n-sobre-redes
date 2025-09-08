import socket
import sqlite3
from datetime import datetime

# ---------------------------
# Inicio de la base de datos
# ---------------------------
def inicializar_db():
    try:
        conn = sqlite3.connect("mensajes.db")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS mensajes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                contenido TEXT NOT NULL,
                fecha_envio TEXT NOT NULL,
                ip_cliente TEXT NOT NULL
            )
        """)
        conn.commit()
        conn.close()
    except sqlite3.Error as e:
        print(f"Error inicializando la base de datos: {e}")
        exit(1)  # Finaliza si no hay BD disponible


# ---------------------------
# Almacena mensaje en la base de datos
# ---------------------------
def guardar_mensaje(contenido, ip_cliente):
    try:
        conn = sqlite3.connect("mensajes.db")
        cursor = conn.cursor()
        fecha_envio = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute(
            "INSERT INTO mensajes (contenido, fecha_envio, ip_cliente) VALUES (?, ?, ?)",
            (contenido, fecha_envio, ip_cliente)
        )
        conn.commit()
        conn.close()
        return fecha_envio
    except sqlite3.Error as e:
        print(f"Error guardando en la base de datos: {e}")
        return None


# ---------------------------
# Configuración del socket TCP/IP
# ---------------------------
def inicializar_socket():
    try:
        servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        servidor.bind(("127.0.0.1", 5000))  # Localhost:5000
        servidor.listen(5)  # Hasta 5 conexiones en cola
        print("Servidor escuchando en 127.0.0.1:5000")
        return servidor
    except OSError as e:
        print(f"Error iniciando el socket: {e}")
        exit(1)


# ---------------------------
# Aceptar conexiones y manejar mensajes
# ---------------------------
def manejar_conexiones(servidor):
    while True:
        cliente_socket, cliente_addr = servidor.accept()
        print(f"Conexión establecida con {cliente_addr}")

        try:
            while True:
                mensaje = cliente_socket.recv(1024).decode("utf-8")
                if not mensaje:  # Cliente cerró la conexión
                    break

                print(f"Mensaje recibido: {mensaje}")
                timestamp = guardar_mensaje(mensaje, cliente_addr[0])

                if timestamp:
                    respuesta = f"Mensaje recibido: {timestamp}"
                else:
                    respuesta = "Error guardando el mensaje."

                cliente_socket.sendall(respuesta.encode("utf-8"))

        except Exception as e:
            print(f"Error durante la comunicación con {cliente_addr}: {e}")
        finally:
            cliente_socket.close()
            print(f"Conexión cerrada con {cliente_addr}")


# ---------------------------
# Programa principal
# ---------------------------
if __name__ == "__main__":
    inicializar_db()
    servidor = inicializar_socket()
    manejar_conexiones(servidor)