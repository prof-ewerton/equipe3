from database.connection import get_db_connection
from entities.infectado_entity import Infectado

class InfectadoRepository:
    
    def find_with_idfilter(self, search_filter):
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM infectado WHERE id = ?", (search_filter,))
            registros = cursor.fetchall()
            
            return registros
        finally:
            conn.close()
        
    def find_with_typefilter(self, search_filter):
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM infectado WHERE type = ?", (search_filter,))
            registros = cursor.fetchall()
                
            return registros
        finally:
            conn.close()
            
    def find_with_alivefilter(self, search_filter):
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM infectado WHERE alive = ?", (search_filter,))
            registros = cursor.fetchall()
            
            return registros
        finally:
            conn.close()
    
    def find_with_lootfilter(self, search_filter):
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM infectado WHERE loot = ?", (search_filter,))
            registros = cursor.fetchall()
            
            return registros
        finally:
            conn.close()