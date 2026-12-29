import os
import sqlite3
import sys
from pathlib import Path
from mcp.server.fastmcp import FastMCP


mcp = FastMCP(
    "Mon SQLite",
    host=os.getenv("HOST", "127.0.0.1"),
    port=int(os.getenv("PORT", "8000")),
)
DB = Path(__file__).parent / "db"


def lire(base: str, requete: str, params: tuple = ()) -> list[dict]:
    """Exécute une requête en lecture seule."""
    conn = sqlite3.connect(f"{(DB / base).as_uri()}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    try:
        return [dict(ligne) for ligne in conn.execute(requete, params)]
    finally:
        conn.close()


@mcp.tool()
def top_bavards(limite: int = 5) -> list[dict]:
    """Renvoie les membres de la communauté qui ont envoyé le plus de messages."""
    return lire(
        "community.db",
        "SELECT name, messages FROM chatters ORDER BY messages DESC LIMIT ?",
        (limite,),
    )


@mcp.tool()
def infos_pays(code_pays: str) -> list[dict]:
    """Renvoie la capitale, la monnaie et la région d'un pays selon la base.

    code_pays : code ISO à 2 lettres, par exemple FR, BI ou CA.
    """
    return lire(
        "world.db",
        "SELECT name, capital, currency, region FROM countries WHERE iso2 = ?",
        (code_pays.upper(),),
    )

@mcp.tool()
def villes_du_pays(code_pays: str, limite: int = 20) -> list[dict]:
    """Renvoie les villes d'un pays par ordre alphabétique (100 au maximum).

    code_pays : code ISO à 2 lettres, par exemple FR, BI ou CA.
    """
    limite = max(1, min(limite, 100))
    return lire(
        "world.db",
        "SELECT name FROM cities WHERE country_code = ? ORDER BY name LIMIT ?",
        (code_pays.upper(), limite),
    )

if __name__ == "__main__":
    transport = "streamable-http" if "--http" in sys.argv else "stdio"
    mcp.run(transport=transport)
