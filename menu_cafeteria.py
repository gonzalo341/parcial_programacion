from gestor_bd import (
    insertar_producto,
    listar_productos,
    actualizar_precio_producto,
    actualizar_stock,
    eliminar_producto
)

print("""
============================
☕ Gestión de la Cafetería
----------------------------
🥐 Agregar nuevo producto
🍪 Listar productos
🥪 Actualizar precio
🥯 Actualizar stock
🍵 Borrar producto
🍞 Salir.
============================
""")

def menu():
    while True:
        opcion = input("Seleccione una opción (1-6): ").strip()

        if opcion == "1":
            nombre = input("Nombre del producto: ").strip()
            id_prod_input = input("ID producto (enter para auto): ").strip()
            id_producto = int(id_prod_input) if id_prod_input != "" else None
            try:
                precio = float(input("Precio: ").strip())
            except:
                print("⚠️ Precio inválido.")
                continue
            try:
                stock = int(input("Stock: ").strip())
            except:
                print("⚠️ Stock inválido.")
                continue
            id_prov_input = input("ID proveedor (enter para auto): ").strip()
            id_proveedor = int(id_prov_input) if id_prov_input != "" else None
            id_cat_input = input("ID categoría (enter para auto): ").strip()
            id_categoria = int(id_cat_input) if id_cat_input != "" else None

            insertar_producto(nombre, id_producto, precio, stock, id_proveedor, id_categoria)

        elif opcion == "2":
            listar_productos()

        elif opcion == "3":
            id_producto = input("ID del producto a actualizar precio: ").strip()
            if not id_producto.isdigit():
                print("⚠️ ID inválido.")
                continue
            try:
                nuevo_precio = float(input("Nuevo precio: ").strip())
            except:
                print("⚠️ Precio inválido.")
                continue
            actualizar_precio_producto(int(id_producto), nuevo_precio)

        elif opcion == "4":
            id_producto = input("ID del producto a actualizar stock: ").strip()
            if not id_producto.isdigit():
                print("⚠️ ID inválido.")
                continue
            try:
                nuevo_stock = int(input("Nuevo stock: ").strip())
            except:
                print("⚠️ Stock inválido.")
                continue
            actualizar_stock(int(id_producto), nuevo_stock)

        elif opcion == "5":
            id_producto = input("ID del producto a eliminar: ").strip()
            if not id_producto.isdigit():
                print("⚠️ ID inválido.")
                continue
            eliminar_producto(int(id_producto))

        elif opcion == "6":
            print("👋 Saliendo. ¡Hasta luego!")
            break

        else:
            print("⚠️ Opción no válida. Intente nuevamente.")

if __name__ == "__main__":
    menu()