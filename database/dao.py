from model.state import State
from database.DB_connect import DBConnect

class DAO:
    @staticmethod
    def get_years():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """ select distinct(year(s.s_datetime)) as year from sighting s """

        cursor.execute(query)

        for row in cursor:
            result.append(int(row['year']))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_shapes(year):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct(s.shape) as shape
                    from sighting s 
                    where YEAR(S.s_datetime) = %s"""

        cursor.execute(query, (year,))

        for row in cursor:
            result.append(row['shape'])

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_nodes():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """ SELECT s.id as id, s.name as name, s.lat as lat, s.lng as lng
                     FROM state s """

        cursor.execute(query)
        for row in cursor:
            result.append(State(row['id'], row['name'], row['lat'], row['lng']))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_edges():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """  SELECT s1.id as id1, s1.name as name1, s1.lat as lat1, s1.lng as lng1,
                            s2.id as id2, s2.name as name2, s2.lat as lat2, s2.lng as lng2
                     FROM neighbor n, state s1, state s2
                     WHERE n.state1 = s1.id and n.state2 = s2.id"""

        cursor.execute(query)

        for row in cursor:
            result.append((State(row['id1'], row['name1'], row['lat1'], row['lng1']), State(row['id2'], row['name2'], row['lat2'], row['lng2']), 0))
            #Inizializzo tutti gli archi a weight = 0

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_weights(year, shape):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select s1.state, s2.state 
                    from neighbor n, sighting s1, sighting s2
                    where n.state1 = s1.state and n.state2 = s2.state and s1.state <> s2.state and
                            s1.shape = %s and s2.shape = %s and YEAR(s1.s_datetime) = %s and YEAR(s2.s_datetime) = %s
                    group by s1.state, s2.state 
                    """

        cursor.execute(query, (shape, shape, year, year))

        for row in cursor:
            result.append(row)

        cursor.close()
        conn.close()
        return result

if __name__ == '__main__':
    weights = DAO.get_weights('cylinder', 2004)
    print(weights)