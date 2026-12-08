"""SQLite storage for the restaurant menu exercise."""

import sqlite3
from contextlib import contextmanager
from pathlib import Path

DB_PATH = Path("restaurante.db")


@contextmanager
def connection():
    db = sqlite3.connect(DB_PATH)
    try:
        db.execute("PRAGMA foreign_keys = ON")
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def crear_db():
    with connection() as db:
        db.execute(
            """CREATE TABLE IF NOT EXISTS categoria (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre VARCHAR(100) UNIQUE NOT NULL
            )"""
        )
        db.execute(
            """CREATE TABLE IF NOT EXISTS plato (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre VARCHAR(100) UNIQUE NOT NULL,
                categoria_id INTEGER NOT NULL,
                FOREIGN KEY (categoria_id) REFERENCES categoria(id)
            )"""
        )


def categorias():
    with connection() as db:
        return db.execute("SELECT id, nombre FROM categoria ORDER BY id").fetchall()


def agregar_categoria(nombre):
    with connection() as db:
        db.execute("INSERT INTO categoria (nombre) VALUES (?)", (nombre,))


def agregar_plato(nombre, categoria_id):
    with connection() as db:
        if db.execute("SELECT 1 FROM categoria WHERE id = ?", (categoria_id,)).fetchone() is None:
            raise ValueError("La categoría seleccionada no existe.")
        db.execute(
            "INSERT INTO plato (nombre, categoria_id) VALUES (?, ?)",
            (nombre, categoria_id),
        )


def obtener_menu():
    with connection() as db:
        return db.execute(
            """SELECT categoria.nombre, plato.nombre
               FROM categoria
               LEFT JOIN plato ON plato.categoria_id = categoria.id
               ORDER BY categoria.id, plato.id"""
        ).fetchall()
