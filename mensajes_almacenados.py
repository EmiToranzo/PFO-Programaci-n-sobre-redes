import sqlite3

def mostrar_mensajes():
    try:
        conn = sqlite3.connect("mensajes.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM mensajes")
        mensajes = cursor.fetchall()
        if mensajes:
            print("Mensajes guardados en la base de datos:\n")
            for m in mensajes:
                print(f"ID: {m[0]}, Contenido: {m[1]}, Fecha: {m[2]}, IP Cliente: {m[3]}")
        else:
            print("No hay mensajes guardados aún.")
        conn.close()
    except sqlite3.Error as e:
        print(f"Error accediendo a la base de datos: {e}")

if __name__ == "__main__":
    mostrar_mensajes()