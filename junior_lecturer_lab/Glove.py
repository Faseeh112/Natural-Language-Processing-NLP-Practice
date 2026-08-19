import numpy as np
glove_path='glove.6B.100d.txt'
embedding_dict={}
with open (glove_path,'r',encoding='utf-8') as file:
    for line in file:
        values=line.split()
        word=values[0]
        vector=list(map(float,values[1:]))
        embedding_dict[word]=vector


def get_embdding(text):
    words=text.split()
    vectors=[embedding_dict[word] for word in words if word in embedding_dict]
    if vectors:
        return sum(vectors)/len(vectors)
    else:
        return [0]*100

# df['Embedding'] = df ['Text'].apply(get_embdding())
print(embedding_dict)

