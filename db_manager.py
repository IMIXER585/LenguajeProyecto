import sqlite3, os

DB_PATH = "database/inventario.db"

def conectar():
    return sqlite3.connect(DB_PATH)

def crear_bd_si_no_existe():
    if not os.path.exists("database"):
        os.makedirs("database")

    con = conectar()
    cur = con.cursor()

    # Crear tabla de usuarios
    cur.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            usuario TEXT UNIQUE NOT NULL,
            contrasena TEXT NOT NULL,
            rol TEXT NOT NULL CHECK(rol IN ('admin', 'empleado'))
        )
    """)

    # Crear tabla de productos
    cur.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            categoria TEXT,
            cantidad INTEGER DEFAULT 0,
            precio REAL DEFAULT 0.0
        )
    """)

    # Verifica si hay usuarios, si no, crea los predeterminados
    cur.execute("SELECT COUNT(*) FROM usuarios")
    if cur.fetchone()[0] == 0:
        cur.execute("INSERT INTO usuarios (nombre, usuario, contrasena, rol) VALUES (?, ?, ?, ?)",
                    ("Andre", "Andre", "ichelle", "admin"))
        con.commit()

    con.close()

def verificar_usuario(usuario, contrasena):
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT nombre, rol FROM usuarios WHERE usuario=? AND contrasena=?", (usuario, contrasena))
    row = cur.fetchone()
    con.close()

    if row:
        return row
    else:
        return None
