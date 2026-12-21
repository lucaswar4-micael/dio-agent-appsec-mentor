"""Exemplo local corrigido: usa parâmetros para consultar o SQLite."""

import sqlite3


def create_database():
    connection = sqlite3.connect(":memory:")
    connection.execute(
        "CREATE TABLE users (username TEXT NOT NULL, password TEXT NOT NULL)"
    )
    connection.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        ("student", "lab-password"),
    )
    return connection


def authenticate(connection, username, password):
    row = connection.execute(
        "SELECT 1 FROM users WHERE username = ? AND password = ?",
        (username, password),
    ).fetchone()
    return row is not None
