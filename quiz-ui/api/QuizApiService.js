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
    name: string,
    text: string,
    possibleAnswers: [{
        text: string,
        isGoodAnswer: boolean
    }]
}
*/
async function addQuestion(question) {
    try {
        await http.post('/questions', question);
        console.log("Question successfuly added !");
    } catch(e) {
        console.log("Error when adding a question : ", e);
    }
}

async function addParticipation(playerName, answers) {
    const { data } = await http.post('/participations', { playerName, answers });
    return data;
}

export const quizService = {getQuizInfo, getQuestion, addQuestion, addParticipation}