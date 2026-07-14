import sqlite3
import hashlib

# Crear o abrir la base de datos
conn = sqlite3.connect("banco.db")
cursor = conn.cursor()

# Tabla de usuarios
cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    saldo REAL DEFAULT 0,
    email TEXT
)
""")

# Tabla de cuentas
cursor.execute("""
CREATE TABLE IF NOT EXISTS cuentas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id INTEGER,
    numero TEXT UNIQUE,
    saldo REAL DEFAULT 0,
    FOREIGN KEY(usuario_id) REFERENCES usuarios(id)
)
""")

# Usuario de prueba
password = "1234"
password_hash = hashlib.md5(password.encode()).hexdigest()

cursor.execute("""
INSERT OR IGNORE INTO usuarios
(username, password_hash, saldo, email)
VALUES (?, ?, ?, ?)
""", (
    "juan",
    password_hash,
    1000,
    "juan@banco.com"
))

# Cuenta de prueba
cursor.execute("""
INSERT OR IGNORE INTO cuentas
(usuario_id, numero, saldo)
VALUES (?, ?, ?)
""", (
    1,
    "99999999",
    1000
))

conn.commit()
conn.close()

print("Base de datos creada correctamente.")