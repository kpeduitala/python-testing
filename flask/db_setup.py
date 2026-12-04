from contextlib import closing
from pathlib import Path
import sqlite3

DATABASE_PATH = Path(__file__).with_name('database.db')


def setup_database(database_path=DATABASE_PATH):
    with closing(sqlite3.connect(database_path)) as conn, conn:
        conn.execute('''CREATE TABLE IF NOT EXISTS users (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            username TEXT UNIQUE NOT NULL,
                            password TEXT NOT NULL
                        )''')
        conn.execute('''CREATE TABLE IF NOT EXISTS data (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            product TEXT NOT NULL,
                            quantity INTEGER NOT NULL,
                            price REAL NOT NULL
                        )''')

if __name__ == '__main__':
    setup_database()
    print("Harjoituksen tietokanta on valmis.")
