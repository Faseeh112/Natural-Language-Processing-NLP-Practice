# import nltk
# nltk.download('punkt_tab')
# text="Hello students. This is our second Lab."
#
# words=nltk.word_tokenize(text)
# word_count=len(words)
# print("Word Count= ",word_count)
#
# sentences=nltk.sent_tokenize(text)
# sentence_count=len(sentences)
# print("Sentence count= ",sentence_count)


import nltk
nltk.download('punkt_tab')
nltk.download('gutenberg')
from nltk.corpus import gutenberg
print(gutenberg.fileids())
text=gutenberg.raw('melville-moby_dick.txt')

words=nltk.word_tokenize(text)
word_count=len(words)
print("Word Count= ",word_count)

sentences=nltk.sent_tokenize(text)
sentence_count=len(sentences)
print("Sentence count= ",sentence_count)

w,s=[],[]
for i in range(0,5):
    w.append(words[i])
    s.append(sentences[i])
print("Words= ",w)
print("Sentence= ",s)
for i in s:
    print(s)