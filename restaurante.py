"""Command-line menu for managing restaurant categories and dishes."""

import sqlite3

import database


def agregar_categoria():
    nombre = input("Introduzca la categoría que desea ingresar:\n > ").strip()
    if not nombre:
        print("El nombre de la categoría no puede estar vacío.")
        return
    try:
        database.agregar_categoria(nombre)
    except sqlite3.IntegrityError:
        print("Esa categoría ya existe.")
    else:
        print(f"Categoría '{nombre}' creada correctamente.")


def agregar_plato():
    categorias = database.categorias()
    if not categorias:
        print("Agrega una categoría antes de crear un plato.")
        return
    print("Selecciona una categoría para añadir el plato:")
    for categoria_id, nombre in categorias:
        print(f"[{categoria_id}] {nombre}")
    try:
        categoria_id = int(input("> "))
    except ValueError:
        print("Introduce un número de categoría válido.")
        return
    nombre = input("Introduce el nombre del nuevo plato:\n > ").strip()
    if not nombre:
        print("El nombre del plato no puede estar vacío.")
        return
    try:
        database.agregar_plato(nombre, categoria_id)
    except ValueError as error:
        print(error)
    except sqlite3.IntegrityError:
        print("Ese plato ya existe.")
    else:
        print(f"Plato '{nombre}' creado correctamente.")


def mostrar_menu():
    menu = database.obtener_menu()
    if not menu:
        print("Todavía no hay categorías.")
        return
    anterior = None
    for categoria, plato in menu:
        if categoria != anterior:
            print(categoria)
            anterior = categoria
        if plato is not None:
            print(f"\t{plato}")


def main():
    database.crear_db()
    acciones = {"1": agregar_categoria, "2": agregar_plato, "3": mostrar_menu}
    print("Bienvenidos al gestor del menú del restaurante")
    while True:
        opcion = input(
            "\nIntroduce una opción:\n"
            "[1] Agregar una categoría\n"
            "[2] Agregar un plato\n"
            "[3] Mostrar menú\n"
            "[4] Salir\n\n > "
        )
        if opcion == "4":
            print("Hasta pronto.")
            break
        accion = acciones.get(opcion)
        if accion:
            accion()
        else:
            print("Opción incorrecta.")


if __name__ == "__main__":
    main()
