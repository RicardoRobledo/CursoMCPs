from fastmcp import FastMCP
import sqlite3
from typing import List, Dict, Any


# MCP Server Instance
mcp = FastMCP('Video Store')

DB_PATH = 'C:\\Users\\RSSpe\\Desktop\\cursomcps\\tienda_videojuegos.db'


def conectar_db():
    """Connect to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    return conn


@mcp.tool()
def listar_tablas() -> List[str]:
    """List all tables in the database."""
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;")
    tablas = cursor.fetchall()
    conn.close()
    return [tabla[0] for tabla in tablas]


@mcp.tool()
def describir_tabla(nombre_tabla: str) -> List[Dict[str, Any]]:
    """Describe the structure of a specific table."""
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute(f"PRAGMA table_info({nombre_tabla});")
    columnas = cursor.fetchall()
    conn.close()
    return [{'cid': col[0], 'name': col[1], 'type': col[2], 'notnull': col[3], 'dflt_value': col[4], 'pk': col[5]} for col in columnas]


@mcp.tool()
def ejecutar_consulta(sql: str) -> List[Dict[str, Any]]:
    """Execute a SQL query and return the results.
    Only SELECT queries are allowed."""

    if not sql.strip().lower().startswith('select'):
        raise ValueError("Only SELECT queries are allowed.")

    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute(sql)
    columnas = [description[0] for description in cursor.description]
    filas = cursor.fetchall()
    conn.close()

    resultados = [dict(zip(columnas, fila)) for fila in filas]
    return resultados


# Start project
if __name__ == '__main__':
    # mcp.run(transport='http', host='127.0.0.1', port=8080, path='/mcp')
    mcp.run()
