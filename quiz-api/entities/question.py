class Question():
    
    def __init__(self, title: str, text: str, image: str, position: int = None, answers: list = None, id: int = None):
        self.id = id
        self.title = title
        self.answers = answers if answers is not None else []
        self.text = text
        self.image = image
        self.position = position
        
    def add_answer(self, text: str, is_correct: bool):
        self.answers.append({"text": text, "isCorrect": is_correct})
        
    def json(self):
        data = {
		    "id": self.id,
		    "title": self.title,
		    "position": self.position,
		    "text": self.text,
		    "image": self.image,
		    "possibleAnswers": []
	    }
        
        for answer in self.answers:
            data["possibleAnswers"].append({
			    "text": answer['text'],
			    "isCorrect": bool(answer['isCorrect'])
		    })
        
        return data