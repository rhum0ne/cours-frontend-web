from database import get_connection

class ParticipationRepository():
    
    def __init__(self):
        pass
    
    def save(self, participation):
        db_connection = get_connection()
        cur = db_connection.cursor()

        # start transaction
        cur.execute("begin")

        # save the participation to db
        insertion_result = cur.execute(
            f"insert into Participations (name, score) values (?, ?)", (participation.name, participation.calculate_score()))

        id = cur.lastrowid
        participation.id = id
        
        # send the request
        cur.execute("commit")

        return participation

    def delete_all(self):
        cn = get_connection()
        cur = cn.cursor()

        cur.execute("DELETE FROM Participations")
        cn.commit()