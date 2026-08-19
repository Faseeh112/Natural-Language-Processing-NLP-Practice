# from sklearn.feature_extraction.text import CountVectorizer
# import pandas as pd
#
# data=[
#     "the man has the cat",
#     "the cat is black",
#     'the man like the cat'
# ]
# vector=CountVectorizer()
# matrix=vector.fit_transform(data)
# bag_mat=matrix.toarray()
# f_n=vector.get_feature_names_out()
# print("Feature name = ",f_n)
#
# print("Vector = ",bag_mat)
#
#
#

    ## Bag of word
import numpy as np
data={'d1':["the",'cat','is','black'],
      'd2':["man",'has','cat'],
      'd3':["cat",'is','cute']
      }
Un_Col=[]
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
        a[i][j]+=1
    i+=1
print("Back of word = \n",a)

     ###### One hot
import numpy as np
data={'d1':["the",'cat','is','black'],
      'd2':["man",'has','cat'],
      'd3':["cat",'is','cute']
      }
Un_Col=[]
for key,value in data.items():
    for k in value:
        if(k not in Un_Col):
            Un_Col.append(k)
print(Un_Col)
one_hot=np.zeros((len(Un_Col),len(Un_Col)))
for i in range(len(Un_Col)):
    one_hot[i][i] = 1
print("One hot encoding = \n",one_hot)


    ### N gram
data={'d1':["the",'cat','is','black'],
      'd2':["man",'has','cat'],
      'd3':["cat",'is','cute']
      }
n=2
n_grams = []
for key, value in data.items():
    for i in range(len(value) - n + 1):
        n_gram = (value[i:i + n])
        n_grams.append(n_gram)
unique_list = []
for row in n_grams:
    sorted_row = sorted(row)
    if sorted_row not in unique_list:
        unique_list.append(sorted_row)
print(unique_list)
import numpy as np
i=0
N_Gram=np.zeros((len(data),len(unique_list)))
for key,value in data.items():
    for j in range(len(value)-n+1):
        v=sorted(value[j:j+n])
        ind=unique_list.index(v)
        N_Gram[i][ind]=1
    i+=1
print("N Gram = \n",N_Gram)


        ########## TF ,IDF
data={'d1':["the",'cat','is','black'],
      'd2':["man",'has','cat'],
      'd3':["cat",'is','cute']
      }
Un_Col=[]
for key,value in data.items():
    for k in value:
        if(k not in Un_Col):
            Un_Col.append(k)
tf=[]
# for TF
for key,value in data.items():
    j=[]
    for i in Un_Col:
        j.append(value.count(i)/len(value))
    tf.append(j)
print("TF = ",tf)
import numpy as np
idf=[]
for i in Un_Col:
    j=0
    for key,value in data.items():
       if i in value:
           j+=1
    idf.append(np.log((len(data)/j)))
print("IDF = ",idf)
tf_idf=[]
for i in tf:
    j=[]
    for d in range(len(i)):
        j.append(i[d]*idf[d])
    tf_idf.append(j)
import pandas as pd
tf_idf = pd.DataFrame(tf_idf, columns=Un_Col)
print("Tf_IDF = \n",tf_idf)