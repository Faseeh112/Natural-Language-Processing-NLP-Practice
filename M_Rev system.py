import nltk
nltk.download("movie_reviews")
from nltk.corpus import movie_reviews
fid=movie_reviews.fileids()
print(fid[1:5])
movie_reviews.categories()
i=1
# for f in fid:
#     print(movie_reviews.words(f))
#     if i==5:
#         break
#     i=i+1
f=movie_reviews.sents(fid[0])
for i in range(0,5):
    print(f[i])

# print(movie_reviews.words(f[0:5]))