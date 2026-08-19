import os
import Lab8
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
# CountVectorizer.fit_transform()
data={'d1':["the",'cat','is','black'],
      'd2':["man",'has','cat'],
      'd3':["cat",'is','cute']
      }
Un_Col=[]
Row=data.keys()
for key,value in data.items():
    for k in value:
        if(k not in Un_Col):
            Un_Col.append(k)
print(Un_Col)
a=np.zeros((len(data.keys()),len(Un_Col)))
i=0
for key,value in data.items():
    for k in value:
        j=Un_Col.index(k)
        a[i][j]=1
    i+=1
print(a)





###############################
# RF WORk


# import numpy as np
# import pandas as pd
# from nltk import sent_tokenize
# import gensim.utils import simple_preprocessing
# import  os
# for files in os.listdir('data'):
#     print(os.listdir())
#     f=open('path')
#     os.path.join('data',files) ## it join two thing
#     data=f.read() ### geting text from the file imgae, audio, voice, etc
#     lst=sent_tokenize((data))
#     corpus=[]
#     for sent in lst:
#         corpus.append(simple_preprocessing(sent))
#
# gensim.models,word2vec(
#     window=5,
#     min_count=2,
