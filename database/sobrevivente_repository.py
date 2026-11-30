from .connection import get_db_connection
from contextlib import closing

class SobreviventeRepository:
    def create_sobrevivente(self, name, age, infected, skill):
        with closing(get_db_connection()) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO sobrevivente (name, age, infected, skill)
                VALUES (?, ?, ?, ?);
            """, (name, age, infected, skill)
            )
            
            conn.commit()
    
    def read_sobrevivente(self, id):
        with closing(get_db_connection()) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM sobrevivente WHERE id = ?
            """, (id)
            )
            sobrevivente_data = cursor.fetchone()
            return sobrevivente_data
    
    def skill_values(self):
        with closing(get_db_connection()) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT DISTINCT skill FROM sobrevivente
            """)
            vals = cursor.fetchall()
            return vals
            
    def update_sobrevivente(self, id, name, age, infected, skill):
        with closing(get_db_connection()) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE sobrevivente
                SET name = ?, age = ?, infected = ?, skill = ?
                WHERE id = ?
            """, (name, age, infected, skill, id)
            )
            
            conn.commit()
