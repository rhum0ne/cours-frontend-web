import axios from 'axios';
const api = axios.create({ baseURL: process.env.VUE_API_URL });

export default {
    async getQuizInfo() {
        const { data } = await api.get('/quiz-info');
        return data;
    },
    async getQuestion(position) {
        const { data } = await api.get('/questions', { params: { position } });
        return data;
    },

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
    async addQuestion(question) {
        
    }
};