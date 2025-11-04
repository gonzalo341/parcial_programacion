import mysql.connector
from mysql.connector import Error

# -----------------------
# Datos de conexión a la base de datos
# -----------------------
HOST = "localhost"
PORT = 3306
USER = "root"
PASSWORD = ""
DATABASE = "cafeteria_db"

# -----------------------
# Obtener conexión a la base de datos
# -----------------------
def obtener_conexion(db=None):
    config = {
        "host": HOST,
        "port": PORT,
        "user": USER,
        "password": PASSWORD,
    }
    if db:
        config["database"] = db
    try:
        conn = mysql.connector.connect(**config)
        return conn
    except Error as e:
        print("❌ Error de conexión:", e)
        return None


def inicializar_bd():
    conn = obtener_conexion()
    if conn is None:
        return
    try:
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{DATABASE}`")
        conn.commit()
    except Error as e:
        print("❌ Error al crear la base de datos:", e)
    finally:
        try:
            cursor.close()
        except:
            pass
        conn.close()

    conn2 = obtener_conexion(DATABASE)
    if conn2 is None:
        return
    try:
        cursor = conn2.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS proveedores (
            id_proveedor INT AUTO_INCREMENT PRIMARY KEY,
            nombre_proveedor VARCHAR(255) NOT NULL
        ) ENGINE=InnoDB;
        """)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS categorias (
            id_categoria INT AUTO_INCREMENT PRIMARY KEY,
            nombre_categoria VARCHAR(255) NOT NULL
        ) ENGINE=InnoDB;
        """)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id_producto INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(255) NOT NULL,
            precio DECIMAL(10,2) NOT NULL,
            stock INT NOT NULL,
            id_proveedor INT,
            id_categoria INT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (id_proveedor) REFERENCES proveedores(id_proveedor) ON DELETE SET NULL ON UPDATE CASCADE,
            FOREIGN KEY (id_categoria) REFERENCES categorias(id_categoria) ON DELETE SET NULL ON UPDATE CASCADE
        ) ENGINE=InnoDB;
        """)
        conn2.commit()
    except Error as e:
        print("❌ Error al crear tablas:", e)
    finally:
        try:
            cursor.close()
        except:
            pass
        conn2.close()

# Ejecutar al importar
if __name__ == "__main__":
    inicializar_bd()