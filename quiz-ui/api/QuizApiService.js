import { http } from "../api/http"

async function getQuizInfo() {
    const { data } = await http.get('/quiz-info');
    return data;
}
async function getQuestion(position) {
    const { data } = await http.get('/questions', { params: { position } });
    return data;
}

/*
question = {
    title: string,
    text: string,
    image: string,
    position: number,
    possibleAnswers: [{
        text: string,
        isCorrect: boolean
    }]
}
*/
async function addQuestion(question) {
    await http.post('/questions', question);
}

async function updateQuestion(id, question) {
    await http.put(`/questions/${id}`, question);
}

async function deleteQuestion(id) {
    await http.delete(`/questions/${id}`);
}

async function addParticipation(playerName, answers) {
    const { data } = await http.post('/participations', { playerName, answers });
    return data;
}

export const quizService = {getQuizInfo, getQuestion, addQuestion, updateQuestion, deleteQuestion, addParticipation}