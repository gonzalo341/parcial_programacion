import mysql.connector
from mysql.connector import Error
from creacion_bd import obtener_conexion, DATABASE, inicializar_bd

# -----------------------
# conexion a la base de datos (o creacion de la base de datos en caso de no existir) 
# -----------------------
inicializar_bd()

# -----------------------
# Insertar un producto a la base de datos
# -----------------------
def insertar_producto(nombre, id_producto, precio, stock, id_proveedor, id_categoria):
    conn = obtener_conexion(DATABASE)
    if conn is None:
        return
    try:
        cursor = conn.cursor()

        # comprobar/crear proveedor
        if id_proveedor is not None:
            cursor.execute("SELECT id_proveedor FROM proveedores WHERE id_proveedor = %s", (id_proveedor,))
            if cursor.fetchone() is None:
                try:
                    cursor.execute("INSERT INTO proveedores (id_proveedor, nombre_proveedor) VALUES (%s, %s)", (id_proveedor, f"Proveedor {id_proveedor}"))
                except Error:
                    cursor.execute("INSERT INTO proveedores (nombre_proveedor) VALUES (%s)", (f"Proveedor {id_proveedor}",))
                    id_proveedor = cursor.lastrowid
        else:
            cursor.execute("INSERT INTO proveedores (nombre_proveedor) VALUES (%s)", ("Proveedor automático",))
            id_proveedor = cursor.lastrowid

        # comprobar/crear categoría
        if id_categoria is not None:
            cursor.execute("SELECT id_categoria FROM categorias WHERE id_categoria = %s", (id_categoria,))
            if cursor.fetchone() is None:
                try:
                    cursor.execute("INSERT INTO categorias (id_categoria, nombre_categoria) VALUES (%s, %s)", (id_categoria, f"Categoría {id_categoria}"))
                except Error:
                    cursor.execute("INSERT INTO categorias (nombre_categoria) VALUES (%s)", (f"Categoría {id_categoria}",))
                    id_categoria = cursor.lastrowid
        else:
            cursor.execute("INSERT INTO categorias (nombre_categoria) VALUES (%s)", ("Categoría automática",))
            id_categoria = cursor.lastrowid

        # insertar producto
        if id_producto is not None and str(id_producto).strip() != "":
            try:
                sql = """INSERT INTO productos (id_producto, nombre, precio, stock, id_proveedor, id_categoria) VALUES (%s, %s, %s, %s, %s, %s)"""
                valores = (id_producto, nombre, precio, stock, id_proveedor, id_categoria)
                cursor.execute(sql, valores)
            except Error:
                sql = """INSERT INTO productos (nombre, precio, stock, id_proveedor, id_categoria) VALUES (%s, %s, %s, %s, %s)"""
                valores = (nombre, precio, stock, id_proveedor, id_categoria)
                cursor.execute(sql, valores)
        else:
            sql = """INSERT INTO productos (nombre, precio, stock, id_proveedor, id_categoria) VALUES (%s, %s, %s, %s, %s)"""
            valores = (nombre, precio, stock, id_proveedor, id_categoria)
            cursor.execute(sql, valores)

        conn.commit()
        print("✅ Producto agregado correctamente.")
    except Error as e:
        print("❌ Error al insertar producto:", e)
    finally:
        try:
            cursor.close()
        except:
            pass
        conn.close()

# -----------------------
# Listar productos guardados en la base de datos en formato de tabla
# -----------------------
def listar_productos():
    conn = obtener_conexion(DATABASE)
    if conn is None:
        return []
    try:
        cursor = conn.cursor()
        sql = """
        SELECT p.nombre, c.nombre_categoria, p.id_producto, p.precio, p.stock, prov.nombre_proveedor
        FROM productos p
        LEFT JOIN categorias c ON p.id_categoria = c.id_categoria
        LEFT JOIN proveedores prov ON p.id_proveedor = prov.id_proveedor
        ORDER BY p.id_producto;
        """
        cursor.execute(sql)
        filas = cursor.fetchall()
        if not filas:
            print("📭 No hay productos registrados.")
            return []

        print("\n────────────────────────────────────────────────────────────────")
        print(f"{'ID':<5} {'NOMBRE':<30} {'CATEGORÍA':<20} {'PRECIO':<10} {'STOCK':<6} {'PROVEEDOR'}")
        print("────────────────────────────────────────────────────────────────")
        for fila in filas:
            nombre, categoria, id_producto, precio, stock, proveedor = fila
            categoria = categoria if categoria else "N/A"
            proveedor = proveedor if proveedor else "N/A"
            print(f"{id_producto:<5} {nombre:<30} {categoria:<20} {float(precio):<10.2f} {stock:<6} {proveedor}")
        print("────────────────────────────────────────────────────────────────\n")
        return filas
    except Error as e:
        print("❌ Error al listar productos:", e)
        return []
    finally:
        try:
            cursor.close()
        except:
            pass
        conn.close()

# -----------------------
# Actualizar precio de un producto guardado
# -----------------------
def actualizar_precio_producto(id_producto, nuevo_precio):
    conn = obtener_conexion(DATABASE)
    if conn is None:
        return
    try:
        cursor = conn.cursor()
        sql = "UPDATE productos SET precio = %s WHERE id_producto = %s"
        cursor.execute(sql, (nuevo_precio, id_producto))
        conn.commit()
        if cursor.rowcount > 0:
            print("💰 Precio actualizado correctamente.")
        else:
            print("⚠️ No se encontró un producto con ese ID.")
    except Error as e:
        print("❌ Error al actualizar precio:", e)
    finally:
        try:
            cursor.close()
        except:
            pass
        conn.close()

# -----------------------
# Actualizar stock de un producto
# -----------------------
def actualizar_stock(id_producto, nuevo_stock):
    conn = obtener_conexion(DATABASE)
    if conn is None:
        return
    try:
        cursor = conn.cursor()
        sql = "UPDATE productos SET stock = %s WHERE id_producto = %s"
        cursor.execute(sql, (nuevo_stock, id_producto))
        conn.commit()
        if cursor.rowcount > 0:
            print("📦 Stock actualizado correctamente.")
        else:
            print("⚠️ No se encontró un producto con ese ID.")
    except Error as e:
        print("❌ Error al actualizar stock:", e)
    finally:
        try:
            cursor.close()
        except:
            pass
        conn.close()

# -----------------------
# Eliminar producto
# -----------------------
def eliminar_producto(id_producto):
    conn = obtener_conexion(DATABASE)
    if conn is None:
        return
    try:
        cursor = conn.cursor()
        sql = "DELETE FROM productos WHERE id_producto = %s"
        cursor.execute(sql, (id_producto,))
        conn.commit()
        if cursor.rowcount > 0:
            print("🗑️ Producto eliminado correctamente.")
        else:
            print("⚠️ No se encontró un producto con ese ID.")
    except Error as e:
        print("❌ Error al eliminar producto:", e)
    finally:
        try:
            cursor.close()
        except:
            pass
        conn.close()