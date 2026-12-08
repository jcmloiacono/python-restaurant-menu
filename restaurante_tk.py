"""Read-only Tkinter view of the restaurant menu."""

import tkinter as tk

import database


def main():
    database.crear_db()
    root = tk.Tk()
    root.title("Menú del restaurante")
    root.resizable(False, False)
    root.config(bd=25, relief="raised")

    tk.Label(root, text="Menú del restaurante", fg="darkgreen",
             font=("Times New Roman", 28, "bold italic")).pack()
    tk.Label(root, text="Menú del día", fg="green",
             font=("Times New Roman", 23, "italic")).pack()
    tk.Label(root, text="").pack()

    menu = database.obtener_menu()
    if not menu:
        tk.Label(root, text="Todavía no hay categorías.").pack()
    anterior = None
    for categoria, plato in menu:
        if categoria != anterior:
            tk.Label(root, text=categoria, fg="black",
                     font=("Times New Roman", 20, "bold italic")).pack()
            anterior = categoria
        if plato is not None:
            tk.Label(root, text=plato, fg="gray",
                     font=("Verdana", 15, "italic")).pack()

    root.mainloop()


if __name__ == "__main__":
    main()
