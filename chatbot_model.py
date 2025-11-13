import json
import random
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

nltk.download('punkt')

# Load intents
with open('intents.json') as f:
    data = json.load(f)

# Prepare training data
sentences = []
labels = []

for intent in data['intents']:
    for pattern in intent['patterns']:
        sentences.append(pattern)
        labels.append(intent['tag'])

# Vectorize text
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(sentences)

# Train model
model = MultinomialNB()
model.fit(X, labels)

def chatbot_response(user_input):
    X_test = vectorizer.transform([user_input])
    prediction = model.predict(X_test)[0]
    for intent in data['intents']:
        if intent['tag'] == prediction:
            return random.choice(intent['responses'])
    return "I'm not sure I understand. Can you please rephrase?"
