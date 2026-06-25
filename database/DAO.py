from database.DB_connect import DBConnect


class DAO():

    @staticmethod
    def getNodi(squadra):
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct `year` 
                    from teams t 
                    where name=%s
                    """

        cursor.execute(query, (squadra,))

        for row in cursor:
            results.append(row["year"])

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllTeams():
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = "select distinct name from teams t order by name asc"

        cursor.execute(query)

        for row in cursor:
            results.append(row["name"])

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getArchi(squadra):
        conn = DBConnect.get_connection()

        results = {}

        cursor = conn.cursor(dictionary=True)
        query = """select a.year as anno1, a2.year as anno2, count(*) as totGiocatori
                    from appearances a, appearances a2 
                    where a.year <> a2.year
                    and a.teamID in (select ID from teams where name=%s)
                    and a2.teamID in (select ID from teams where name=%s)
                    and a.playerID = a2.playerID
                    group by a.year, a2.year """

        cursor.execute(query, (squadra,squadra,))

        for row in cursor:
            results[f'{row['anno1']}-{row['anno2']}'] = row["totGiocatori"]

        cursor.close()
        conn.close()
        return results

