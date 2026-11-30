
from database.connection import get_db_connection
from contextlib import closing


def install():
    with closing(get_db_connection()) as conn:
        cursor = conn.cursor()
        
        cursor.execute("""
            DROP TABLE IF EXISTS sobrevivente;
        """)
        
        cursor.execute("""
            DROP TABLE IF EXISTS abrigo;
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sobrevivente (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER,
                infected BOOLEAN,
                skill TEXT
            );
        """)

        cursor.execute("""
            INSERT INTO sobrevivente (name, age, infected, skill)
            VALUES
                ('Marcos', 23, 0, 'rapido'),
                ('Julia', 53, 0, 'forte'),
                ('Murilo', 27, 0, 'inteligente'),
                ('Mateus', 29, 1, 'forte'),
                ('João', 34, 0, 'inteligente');
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS abrigo (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                capacidade INTEGER,
                seguro BOOLEAN,
                localizacao TEXT
            );
        """)

        cursor.execute("""
            INSERT INTO abrigo (nome, capacidade, seguro, localizacao)
            VALUES
                ('Abrigo do Norte', 50, 0, 'miami'),
                ('Abrigo do Sul', 100, 0, 'miami'),
                ('Abrigo do Leste', 70, 0, 'londrina'),
                ('Abrigo do Oeste', 30, 1, 'garanhuns'),
                ('Abrigo do Noroeste', 80, 0, 'londrina');
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS infectado (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                type TEXT NOT NULL,
                alive BOOLEAN,
                loot TEXT
            );
        """)
        
        cursor.execute("""
            INSERT INTO infectado (type, alive, loot)
            VALUES
                ('runner', 1, 'retalho'),
                ('tank', 0, 'carne enlatada'),
                ('normal', 1, 'carne enlatada'),
                ('runner', 1, 'taco de beisebal'),
                ('normal', 1, 'arma de fogo');
        """)

        conn.commit()

if __name__ == "__main__":
    install()