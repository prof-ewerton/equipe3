from database.connection import get_db_connection
from entities.abrigo_entity import Abrigo


class abrigoRepository:

    def create(self, nome, capacidade, seguro, localizacao) -> Abrigo:
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            sql = "INSERT INTO abrigo (nome, capacidade, seguro, localizacao) VALUES (?, ?, ?, ?)"
            valores = (nome, capacidade, seguro, localizacao)
            cursor.execute(sql, valores)
            conn.commit()
            abrigo = Abrigo(
                id=cursor.lastrowid,
                nome=nome,
                capacidade=capacidade,
                seguro=seguro,
                localizacao=localizacao
            )
            return abrigo
        finally:
            conn.close()
    
    def delete(self, abrigo_id):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            sql = "DELETE FROM abrigo WHERE id = ?"
            cursor.execute(sql, (abrigo_id,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            conn.close()

# Deletes por especificacoes
    def delete_tipo(self, abrigo_tipo):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            sql = "DELETE FROM abrigo WHERE nome = ?"
            cursor.execute(sql, (abrigo_tipo,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            conn.close()
            
    def delete_boolean(self, abrigo_boolean):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            sql = "DELETE FROM abrigo WHERE seguro = ?"
            cursor.execute(sql, (abrigo_boolean,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            conn.close()
            
    def delete_integer(self, abrigo_integer):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            sql = "DELETE FROM abrigo WHERE capacidade = ?"
            cursor.execute(sql, (abrigo_integer,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            conn.close()