from database import get_connection
from entities.question import Question


class QuestionRepository:
    def __init__(self):
        pass
        # self.connection = connection

    def save(self, question) -> Question:
        cn = get_connection()
        cur = cn.cursor()

        # start transaction
        cur.execute("begin")

        # save the question to db
        insertion_result = cur.execute(
            f"insert into Questions (title, position, text, image) values (?, ?, ?, ?)", (question.title, question.position, question.text, question.image))
        
        id = cur.lastrowid
        question.id = id
        
        for answer in question.answers:
            cur.execute(
                f"insert into QuestionAnswers (question, text, is_correct) values (?, ?, ?)", (id, answer['text'], answer['isCorrect']))

        # send the request
        cur.execute("commit")

        # in case of exception, rollback the transaction
        #cur.execute('rollback')
        return question

    def update(self, old: Question, new: Question) -> Question:
        cn = get_connection()
        cur = cn.cursor()

        cur.execute("begin")
        
        
        start = min(old.position, new.position)
        end = max(old.position, new.position)
        self.shift_positions(start, end, -1 if new.position > old.position else 1)
        # Update the question in the database
        cur.execute(
            f"UPDATE Questions SET title = ?, position = ?, text = ?, image = ? WHERE id = ?", 
            (new.title, new.position, new.text, new.image, old.id)
        )

        # Update the answers for the question
        cur.execute(
            f"DELETE FROM QuestionAnswers WHERE question = ?", (old.id,)
        )

        for answer in new.answers:
            cur.execute(
                f"insert into QuestionAnswers (question, text, is_correct) values (?, ?, ?)", (old.id, answer['text'], answer['isCorrect'])
            )

        # send the request
        cur.execute("commit")

        return new

    def find_by_id(self, id: int) -> Question:
        cn = get_connection()
        cur = cn.cursor()

        # get the question from db
        cur.execute(
            f"select * from Questions where id = ?", (id,))
        
        question_row = cur.fetchone()
        
        if not question_row:
            return None
        
        question = Question(title=question_row[1], text=question_row[2], position=question_row[3], image=question_row[4], id=question_row[0])
        
        self.add_question_answers(question, cur)
        
        return question

    def delete_all(self):
        cn = get_connection()
        cur = cn.cursor()

        cur.execute("DELETE FROM Questions")
        cn.commit()

    def delete(self, id: int):
        cn = get_connection()
        cur = cn.cursor()

        cur.execute("DELETE FROM Questions WHERE id = ?", (id,))
        
        cn.commit()
        
    def get_all(self) -> list[Question]:
        cn = get_connection()
        cur = cn.cursor()

        # get all questions from db
        cur.execute(
            f"select * from Questions")
        
        question_rows = cur.fetchall()
        
        questions = []
        
        for question_row in question_rows:
            question = Question(title=question_row[1], position=question_row[3], text=question_row[2], image=question_row[4], id=question_row[0])
            self.add_question_answers(question, cur)
            questions.append(question)
            
        questions.sort(key=lambda q: q.position)
        
        return questions
        
    def position_exists(self, position: int) -> bool:
        cn = get_connection()
        cur = cn.cursor()

        # check if a question with the given position exists
        cur.execute(
            f"select count(*) from Questions where position = ?", (position,))
        
        result = cur.fetchone()
        
        return result[0] > 0
    
    def shift_positions(self, position: int, old_position: int = None, step: int = 1):
        max_pos = old_position if old_position is not None else int(1e9) #ca m'étonnerait que l'on ait autant de question un jour :)
        
        cn = get_connection()
        cur = cn.cursor()

        # start transaction
        cur.execute("begin")

        # shift the positions of the questions with position >= given position
        cur.execute(
            f"update Questions set position = position + ? where position >= ? and position <= ?", (step, position, max_pos)
        )
        
        # send the request
        cur.execute("commit")
        
    def find_by_position(self, position: int) -> Question:
        cn = get_connection()
        cur = cn.cursor()

        # get the question from db
        cur.execute(
            f"select * from Questions where position = ?", (position,))
        
        question_row = cur.fetchone()
        
        if not question_row:
            return None
        
        question = Question(title=question_row[1], text=question_row[2], position=question_row[3], image=question_row[4], id=question_row[0])
        self.add_question_answers(question, cur)
        
        return question
    
    def add_question_answers(self, question: Question, cur):
        # get the answers for the question
        cur.execute(
            f"select * from QuestionAnswers where question = ?", (question.id,))
        
        answer_rows = cur.fetchall()
        
        for answer_row in answer_rows:
            question.add_answer(answer_row[2], answer_row[3])