# import json
# import re
# import pandas as pd
# from nltk.corpus import stopwords
# from nltk.tokenize import word_tokenize
# from nltk.stem import WordNetLemmatizer
#
# # file_path = 'intents.json'
#
# # with open(file_path, 'r', encoding='utf-8') as f:
# #     data = json.load(f)
#
# data=pd.read_csv("data.csv")
# lemmatizer = WordNetLemmatizer()
# stop_words = set(stopwords.words('english'))
#
# def Preprocess_text(text):
#     text = text.lower()
#     words = word_tokenize(text)
#     words = [lemmatizer.lemmatize(word) for word in words if word not in stop_words]
#     return ' '.join(words)
#
#
# preprocessed_data = []
# for intent in data:
#     Preprocess_texts = [Preprocess_text(text) for text in intent['question']]
#     Preprocess_responses = [Preprocess_text(response) for response in intent['answer']]
#     preprocessed_data.append([Preprocess_texts,Preprocess_responses])
# print(preprocessed_data)
#
#
# # output_file = 'preprocessed_intents.json'
# # with open(output_file, 'w', encoding='utf-8') as f:
# #     json.dump(preprocessed_data, f, indent=4, ensure_ascii=False)
#
# # print(f"Preprocessed data saved: {output_file}")
#
#
# ###################################### module 1 ################3
#
# from gensim.models import Word2Vec
#
# # import json
# # from nltk.corpus import stopwords
# # from nltk.tokenize import word_tokenize
# # from nltk.stem import WordNetLemmatizer
# #
# #
# # file_path = 'person_keypoints_train2017.json'
# #
# # with open(file_path, 'r', encoding='utf-8') as f:
# #     data = json.load(f)
# #
# # print("person_keypoints_train2017.json = ",data.keys())
# #
# # file_path = 'instances_train2017.json'
# #
# # with open(file_path, 'r', encoding='utf-8') as f:
# #     data = json.load(f)
# # print("instances_train2017.json = ",data.keys())
# #
# # file_path = 'captions_train2017.json'
# #
# # with open(file_path, 'r', encoding='utf-8') as f:
# #     data = json.load(f)
# #
# # print("captions_train2017.json = ",data.keys())



import pandas as pd
import re
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
import nltk

df = pd.read_csv('data.csv')

df.dropna(subset=['question', 'answer'], inplace=True)

df['question'] = df['question'].str.lower()
df['answer'] = df['answer'].str.lower()

def clean_text(text):
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

df['question'] = df['question'].apply(clean_text)
df['answer'] = df['answer'].apply(clean_text)

# Tokenization
df['question_tokens'] = df['question'].apply(word_tokenize)
df['answer_tokens'] = df['answer'].apply(word_tokenize)

# Remove stopwords
stop_words = set(stopwords.words('english'))
df['question_tokens'] = df['question_tokens'].apply(
    lambda tokens: [word for word in tokens if word not in stop_words]
)
df['answer_tokens'] = df['answer_tokens'].apply(
    lambda tokens: [word for word in tokens if word not in stop_words]
)

lemmatizer = WordNetLemmatizer()
df['question_tokens'] = df['question_tokens'].apply(
    lambda tokens: [lemmatizer.lemmatize(word) for word in tokens]
)
df['answer_tokens'] = df['answer_tokens'].apply(
    lambda tokens: [lemmatizer.lemmatize(word) for word in tokens]
)