"""Exemplo deliberadamente vulnerável para revisão local; não exponha como serviço."""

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
    query = (
        "SELECT 1 FROM users WHERE username = '"
        + username
        + "' AND password = '"
        + password
        + "'"
    )
    return connection.execute(query).fetchone() is not None
