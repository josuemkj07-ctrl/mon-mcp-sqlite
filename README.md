# Mon MCP SQLite

Un serveur [MCP](https://modelcontextprotocol.io) en Python qui permet à une IA (Claude, Copilot, etc.) d'interroger deux bases SQLite en langage naturel.

Exemple : « Qui sont les 3 membres les plus bavards ? » L'IA choisit le bon outil, le serveur interroge la base et renvoie le résultat.

## Exemple d'utilisation

Le serveur, déployé sur Render, est appelé depuis Claude :

![Claude utilise le serveur pour afficher les 3 membres les plus bavards : Zephyr, Harper et Tatum](images/exemple-claude.webp)

## Outils disponibles

| Outil | Rôle | Paramètres |
|---|---|---|
| `top_bavards` | Membres ayant envoyé le plus de messages | `limite` (5 par défaut) |
| `infos_pays` | Capitale, monnaie et région d'un pays | `code_pays` (ex. `FR`) |
| `villes_du_pays` | Villes d'un pays, par ordre alphabétique | `code_pays`, `limite` (20 par défaut, 100 au maximum) |

## Fonctionnement

```text
Claude ou VS Code  ->  serveur MCP (mon_sqlite.py)  ->  bases SQLite
```

Le même code fonctionne avec deux transports :

- **STDIO** : en local, l'application lance elle-même le serveur
- **Streamable HTTP** : à distance, par une URL

## Lancer le projet

Prérequis : Python 3.10 ou plus.

```bash
git clone https://github.com/josuemkj07-ctrl/mon-mcp-sqlite.git
cd mon-mcp-sqlite
pip install -r requirements.txt
python mon_sqlite.py --http
```

Le serveur écoute sur `http://127.0.0.1:8000/mcp`. Sans `--http`, il démarre en STDIO.

Pour le tester avec l'inspecteur MCP (Node.js requis) :

```bash
npx @modelcontextprotocol/inspector
```

## Déploiement sur Render

| Réglage | Valeur |
|---|---|
| Build Command | `pip install -r requirements.txt` |
| Start Command | `python mon_sqlite.py --http` |
| Variable d'environnement | `HOST=0.0.0.0` |

Render fournit la variable `PORT` automatiquement.

## Sécurité

- Bases ouvertes en lecture seule
- Requêtes SQL paramétrées, contre les injections
- Pas d'authentification : à réserver à des données de démonstration

## Limites

Les données sont des données d'exemple et ne reflètent pas toujours les changements récents. Par exemple, la base indique Bujumbura comme capitale du Burundi : c'est la capitale économique et l'ancienne capitale politique, un rôle confié à Gitega depuis 2019.

## Crédits

Projet réalisé en suivant le cours *The Complete Model Context Protocol (MCP) Masterclass* de Paulo Dichone. Les bases de données proviennent du [dépôt du cours](https://github.com/pdichone/mcp-course-code).
