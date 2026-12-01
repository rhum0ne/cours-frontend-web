from quiz import get_quiz_size
from repositories.questionRepository import QuestionRepository

question_repository = QuestionRepository()

class Participation():
    
    def __init__(self, name:str, responses: list, id: int = None):
        self.name = name
        self.responses = responses
        self.id = id

    def is_valid(self) -> bool:
        return len(self.responses) == get_quiz_size()
    
    def calculate_score(self):
        questions = question_repository.get_all()
        
        score = 0
        
        for i in range(len(self.responses)):
            if questions[i].answers[self.responses[i]-1]['isCorrect'] == True:
                score += 1
        
        return score
    
    def json(self):
        return {
            "id": self.id,
            "playerName": self.name,
            "score": self.calculate_score(),
        }