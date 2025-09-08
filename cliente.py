import socket

# ---------------------------
# Inicialización del cliente
# ---------------------------
def iniciar_cliente():
    try:
        # Crear socket TCP/IP
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # Conectar al servidor en localhost:5000
        cliente.connect(("127.0.0.1", 5000))
        print("Conectado al servidor en 127.0.0.1:5000")

        while True:
            # Pedir mensaje al usuario
            mensaje = input("Escriba un mensaje (o 'éxito' para salir): ").strip()

            # Salir si escribe 'éxito'
            if mensaje.lower() == "éxito":
                print("Finalizando conexión con el servidor...")
                break

            # Evitar enviar mensajes vacíos
            if not mensaje:
                print("No puede enviar un mensaje vacío.")
                continue

            # Enviar mensaje al servidor
            cliente.sendall(mensaje.encode("utf-8"))

            # Esperar respuesta del servidor
            respuesta = cliente.recv(1024).decode("utf-8")
            print(f"Respuesta del servidor: {respuesta}")

    except ConnectionRefusedError:
        print("No se pudo conectar al servidor. ¿Está corriendo el servidor?")
    except Exception as e:
        print(f"Ocurrió un error: {e}")
    finally:
        # Cerrar siempre la conexión
        cliente.close()
        print("Cliente desconectado.")


# ---------------------------
# Programa principal
# ---------------------------
if __name__ == "__main__":
    iniciar_cliente()
