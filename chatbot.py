import json

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Load dataset
with open("training_data.json") as file:

    data = json.load(file)



questions = [i['question'] for i in data['data']]

answers = [i['answer'] for i in data['data']]


vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(questions)



def chatbot_response(user_text):

    user_vec = vectorizer.transform([user_text])

    similarity = cosine_similarity(user_vec, X)

    index = similarity.argmax()

    return answers[index]