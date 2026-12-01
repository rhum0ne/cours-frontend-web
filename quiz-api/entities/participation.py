from quiz import get_quiz_size

class Participation():
    
    def __init__(self, name:str, responses: list, id: int = None):
        self.name = name
        self.responses = responses
        self.id = id

    def is_valid(self) -> bool:
        return len(self.responses) == get_quiz_size()
    
    def calculate_score(self):
        return 0