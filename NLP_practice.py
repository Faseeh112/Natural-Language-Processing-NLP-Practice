from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
#
#
# # nltk.download('stopwords')
# sent='The cat is black'
# lst=set(stopwords.words('english'))
# tokens=word_tokenize(sent.lower())
#
# print(tokens)
# new_tokens=[word for word in tokens if word.isalnum() and word not in lst]
# print(new_tokens)
# lemmati=WordNetLemmatizer()
# lem_token=[lemmati.lemmatize(word) for word in new_tokens]
# print(lem_token)

import pandas as pd
df=pd.read_csv
col=[]
df=df(col)
df_new=df.drop(col)

def process(sent):
    lst=set(stopwords.words('english'))
    tokens=word_tokenize(sent.lower())

    print(tokens)
    new_tokens=[word for word in tokens if word.isalnum() and word not in lst]
    print(new_tokens)
    lemmati=WordNetLemmatizer()
    lem_token=[lemmati.lemmatize(word) for word in new_tokens]
    return ().join(lem_token)

pp_token=df_new['Text'].apply(process)

