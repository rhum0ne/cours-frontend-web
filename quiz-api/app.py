import hashlib

from flask_cors import CORS
from flask import Flask, request
import hashlib
from jwt_utils import build_token
from entities.question import Question
from entities.participation import Participation
from database import reset_database
from quiz import get_quiz_size, get_scores

from repositories.questionRepository import QuestionRepository
from repositories.participationRepository import ParticipationRepository


app = Flask(__name__)
CORS(app)

question_repository = QuestionRepository()
participation_repository = ParticipationRepository()

password = b"_M\xcc;Z\xa7e\xd6\x1d\x83'\xde\xb8\x82\xcf\x99"

@app.route('/')
def hello_world():
	x = 'world'
	return f"Hello, {x}"

@app.route('/quiz-info', methods=['GET'])
def GetQuizInfo():
	return {"size": get_quiz_size(), "scores": get_scores()}, 200

@app.route('/questions/<int:id>', methods=['GET'])
def GetQuestion(id):
	# auth = request.headers.get('Authorization')

	question = question_repository.find_by_id(id)

	if not question:
		return {"message": "Question not found"}, 404
	
	return question.json(), 200

@app.route('/login', methods=['POST'])
def Login():
    payload = request.get_json()
    
    tried_password = payload['password'].encode('utf-8')
    hashed_tried_password = hashlib.md5(tried_password).digest()
    
    if hashed_tried_password != password:
        return {"message": "Unauthorized"}, 401
    
    return {"token": build_token()}, 200

@app.route('/questions', methods=['POST'])
def create_question():
	auth = request.headers.get('Authorization')
 
	if not auth:
		return {"message": "Unauthorized"}, 401

	json = request.get_json()
 
	position=json['position']
 
	question = Question(title=json['title'], text=json['text'], image=json['image'])
	for answer in json['possibleAnswers']:
		question.add_answer(answer['text'], answer['isCorrect']) 

	if question_repository.position_exists(position):
		question_repository.shift_positions(position)
  
	question.position = position

	q = question_repository.save(question)
	return {
		"id": q.id
		}, 200

@app.route('/questions', methods=['GET'])
def get_question_at_position():
	position = request.args.get('position')
	question = question_repository.find_by_position(position)
	if not question:
		return {"message": "Question not found"}, 404
	
	return question.json(), 200

@app.route('/questions/<int:question_id>', methods=['PUT'])
def update_question(question_id):
	auth = request.headers.get('Authorization')
 
	if not auth:
		return {"message": "Unauthorized"}, 401

	old_question = question_repository.find_by_id(question_id)
	if not old_question:
		return {"message": "Question not found"}, 404

	json = request.get_json()
	new_question = Question(title=json['title'], position=json['position'], text=json['text'], image=json['image'])

	for answer in json['possibleAnswers']:
		new_question.add_answer(answer['text'], answer['isCorrect'])

	try:
		question_repository.update(old_question, new_question)
	except:
		return {"message": "Error updating question"}, 500

	return {"message": "Question updated successfully"}, 204

@app.route('/questions/<int:question_id>', methods=['DELETE'])
def delete_question(question_id):
	auth = request.headers.get('Authorization')
 
	if not auth:
		return {"message": "Unauthorized"}, 401

	question = question_repository.find_by_id(question_id)

	if not question:
		return {"message": "Question not found"}, 404

	try:
		question_repository.delete(question_id)
		question_repository.shift_positions(position=question.position, old_position=None, step=-1)
	except:
		return {"message": "Error deleting question"}, 500
 
	return {"message": "Question deleted successfully"}, 204

@app.route('/questions/all', methods=['DELETE'])
def delete_all_questions():
	auth = request.headers.get('Authorization')
 
	if not auth:
		return {"message": "Unauthorized"}, 401

	try:
		question_repository.delete_all()
	except Exception as e:
		return {"message": "Error deleting questions"}, 500
 
	return {"message": "All questions deleted"}, 204

@app.route('/participations/all', methods=['DELETE'])
def delete_all_participations():
	auth = request.headers.get('Authorization')
 
	if not auth:
		return {"message": "Unauthorized"}, 401

	try:
		participation_repository.delete_all()
	except:
		return {"message": "Error deleting participations"}, 500
 
	return {"message": "All participations deleted"}, 204


@app.route('/participations', methods=['POST'])
def create_participation():
	json = request.get_json()
 
	name = json['playerName']
	responses = json['answers']
 
	participation = Participation(name=name, responses=responses)
 
	if not participation.is_valid():
		return {"message": "Invalid answers size"}, 400
 
	participation_repository.save(participation)
 
	return {"message": "Participation created successfully"}, 201

@app.route('/rebuild-db', methods=['POST'])
def RebuildDB():
	auth = request.headers.get('Authorization')
 
	if not auth:
		return {"message": "Unauthorized"}, 401
    
	reset_database()
	return 'Ok', 200

if __name__ == "__main__":
    app.run()