import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from sklearn.preprocessing import LabelEncoder

# nltk.download('punkt')
# nltk.download('stopwords')
# nltk.download('wordnet')

stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

glove_path = 'glove.6B.100d.txt'
embedding_dict = {}

with open(glove_path, 'r', encoding='utf-8') as file:
    for line in file:
        values = line.split()
        word = values[0]
        vector = list(map(float, values[1:]))
        embedding_dict[word] = vector

def preprocess_text(text):
    tokens = word_tokenize(text.lower())
    filtered_tokens = [word for word in tokens if word.isalnum() and word not in stop_words]
    lemmatized_tokens = [lemmatizer.lemmatize(word) for word in filtered_tokens]
    return ' '.join(lemmatized_tokens)

def get_embedding(text):
    words = text.split()
    vectors = [embedding_dict[word] for word in words if word in embedding_dict]
    if vectors:
        summed_vector = [sum(x) for x in zip(*vectors)]
        return [x / len(vectors) for x in summed_vector]
    else:
        return [0] * 100

# FCNN model
model = Sequential([
    Dense(128, input_dim=100, activation='relu'),
    Dense(64, activation='relu'),
    Dense(3, activation='softmax')
])
model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

# Label encoder for sentiments
label_encoder = LabelEncoder()
label_encoder.classes_ = np.array(['negative', 'neutral', 'positive'])

def predict_sentiment(sentence):
    processed_sentence = preprocess_text(sentence)
    embedding = get_embedding(processed_sentence)
    prediction = model.predict(np.array([embedding]))
    sentiment_index = np.argmax(prediction)
    sentiment = label_encoder.inverse_transform([sentiment_index])[0]
    confidence = prediction[0][sentiment_index] * 100  # Convert to percentage
    return sentiment, confidence

# Loop for user input
for i in range(10):
    example_sentence = input("Enter a sentence: ")
    sentiment, confidence = predict_sentiment(example_sentence)
    print(f"Sentiment: {sentiment} (Confidence: {confidence:.2f}%)")