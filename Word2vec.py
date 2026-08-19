import numpy as np
from nltk.tokenize import word_tokenize
from keras.models import Sequential
from keras.layers import Dense, Activation

data="The sunshine evrey morning give pleasent feeling"
data=word_tokenize(data)
w=3
l=[]
target=[]
features=[]
pos=1
for i in range((len(data)-w+1)):
#    l.append(data[i:i+w])
    l=data[i:i+w]
    feature=[w for i,w in enumerate(l) if i!=pos]
    target.append(l[pos])
    features.append(feature)
print(target)
print(features)
test=["The","black","cat"]
# target=[]
# for i,w in  enumerate(test):
#     if i!=pos:
#         target.append(w)
#     else:
#         feature.append(w)
# print(l)
#
# f=[]
# la=[]
# ind=2
# for i in l:
#     la.append(i[:-ind:])
#     f.append(i[ind])
# print(la)
# print(f)

model = Sequential([
    Dense(2, activation='relu'),
    Dense(1, activation='softmax')
])