# from nltk import word_tokenize,WordNetLemmatizer
# from nltk.corpus import stopwords
# import pandas as pd
# data=pd.read_csv('sentimentdataset.csv')
# # X=data.iloc[:,[2,3,4,6,8,9,10]].values
# # print(X)
# df=data[['Text','Sentiment','Timestamp','Platform','Likes',"Retweets",'Country']]
# # print(df)
# df.dropna()
# # print(X[6][0])
# print(len(df))
# for i in range(len(df)):
#     df['Text'][i]=word_tokenize(df['Text'][i])
#
# # stop_words = set(stopwords.words('english'))
# # for i in range(len(X)):
# #     X[i][0] = [word for word in X[i][0] if word.lower() not in stop_words]
# # print(X[6][0])
#
# # lemmatizer = WordNetLemmatizer()
# # for i in range(len(X)):
# #     X[i][0] = [lemmatizer.lemmatize(word) for word in X[i][0]]
# # print(X)


# import pandas as pd
# import nltk
# from nltk.corpus import stopwords
# from nltk.tokenize import word_tokenize
# from nltk.stem import WordNetLemmatizer
#
# nltk.download('punkt')  # For tokenization
# nltk.download('stopwords')  # For stopword list
# nltk.download('wordnet')  # For WordNet lemmatization
#
# data = pd.read_csv("sentimentdataset.csv")
#
# df = data[['Text', 'Sentiment']]
#
# stop_words = set(stopwords.words('english'))
# lemmatizer = WordNetLemmatizer()
#
#
# def preprocess_text(text):
#     tokens = word_tokenize(text.lower())
#     # Remove stopwords
#     filtered_tokens = [word for word in tokens if word not in stop_words]
#     # Lemmatize the words
#     lemmatized_tokens = [lemmatizer.lemmatize(word) for word in filtered_tokens]
#     return ' '.join(lemmatized_tokens)  # Return the cleaned text
#
# df['Processed_Text'] = df['Text'].apply(preprocess_text)
# print(df[['Text', 'Processed_Text', 'Sentiment']].head())
#
# import os
#
# glove_path='glove.6B.100d.txt'
# embedding_dict={}
# with open (glove_path,'r',encoding='utf-8') as file:
#     for line in file:
#         values=line.split()
#         word=values[0]
#         vector=list(map(float,values[1:]))
#         embedding_dict[word]=vector
#
#
# def get_embdding(text):
#     words=text.split()
#     vectors=[embedding_dict[word] for word in words if word in embedding_dict]
#     if vectors:
#         return sum(vectors)/len(vectors)
#     else:
#         return [0]*100
#
# # df['Embedding'] = df ['Text'].apply(get_embdding)
# df['Embedding'] = df['Processed_Text'].apply(get_embdding)


# import pandas as pd
# import nltk
# from nltk.corpus import stopwords
# from nltk.tokenize import word_tokenize
# from nltk.stem import WordNetLemmatizer
#
# nltk.download('punkt')  # For tokenization
# nltk.download('stopwords')  # For stopword list
# nltk.download('wordnet')  # For WordNet lemmatization
#
# data = pd.read_csv("sentimentdataset.csv")
#
# df = data[['Text', 'Sentiment']]
#
# stop_words = set(stopwords.words('english'))
# lemmatizer = WordNetLemmatizer()
#
#
# def preprocess_text(text):
#     tokens = word_tokenize(text.lower())
#     # Remove stopwords
#     filtered_tokens = [word for word in tokens if word not in stop_words]
#     # Lemmatize the words
#     lemmatized_tokens = [lemmatizer.lemmatize(word) for word in filtered_tokens]
#     return ' '.join(lemmatized_tokens)  # Return the cleaned text
#
#
# df['Processed_Text'] = df['Text'].apply(preprocess_text)
#
# print(df[['Text', 'Processed_Text', 'Sentiment']].head())
# # Load GloVe embeddings
#
# import os
#
# glove_path = 'glove.6B.100d.txt'
#
# embedding_dict = {}
#
# with open (glove_path,'r', encoding='utf-8') as file:
#     for line in file:
#         values = line.split()
#         word = values[0]
#         vector = list(map(float, values[1:]))
#         embedding_dict[word] = vector
#
# def get_embedding(text):
#     words=text.split()
#     vectors=[embedding_dict[word] for word in words if word in embedding_dict]
#     if vectors:
#         return sum(vectors)/len(vectors)
#     else:
#         return [0]*100
#
# df['Embedding'] = df['Processed_Text'].apply(get_embedding)


import pandas as pd
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

data = pd.read_csv("sentimentdataset.csv")

df = data[['Text', 'Sentiment']]

stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()


def preprocess_text(text):
    tokens = word_tokenize(text.lower())
    filtered_tokens = [word for word in tokens if word not in stop_words]
    lemmatized_tokens = [lemmatizer.lemmatize(word) for word in filtered_tokens]
    return ' '.join(lemmatized_tokens)  # Return the cleaned text

df['Processed_Text'] = df['Text'].apply(preprocess_text)
print(df[['Text', 'Processed_Text', 'Sentiment']].head())
glove_path = 'glove.6B.100d.txt'

embedding_dict = {}

with open(glove_path, 'r', encoding='utf-8') as file:
    for line in file:
        values = line.split()
        word = values[0]
        vector = list(map(float, values[1:]))
        embedding_dict[word] = vector

def get_embedding(text):
    words = text.split()
    vectors = [embedding_dict[word] for word in words if word in embedding_dict]
    if vectors:
        return sum(vectors) / len(vectors)
    else:
        return [0] * 100

df['Embedding'] = df['Processed_Text'].apply(get_embedding)