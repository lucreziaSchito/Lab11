from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def read_all_stations():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT id, nome, localita FROM stazione"""
        cursor.execute(query)

        result = []
        for row in cursor:
            s = Stazione(row["id"], row["nome"], row["localita"])
            result.append(s)
        return result


    @staticmethod
    def read_all_route(dizionario_stazioni):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """SELECT id, id_stazione1, id_stazione2, anno FROM tratta"""
        cursor.execute(query)

        result = []
        for row in cursor:
            stazione1 = dizionario_stazioni[row["id_stazione1"]]
            stazione2 = dizionario_stazioni[row["id_stazione2"]]
            t = Tratta(row["id"], stazione1, stazione2, row["anno"])
            result.append(t)
        return result



