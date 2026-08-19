import nltk
from nltk.corpus import movie_reviews
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
#
# #### downloading requied nltk datasets
# # nltk.download('movie_reviews')
# # nltk.download('punkt')
# # nltk.download('stopwords')
# # nltk.download('wordnet') # Lexical dataset
#
# # Load the movie_reviews data
# documents=[(list(movie_reviews.words(fileid)),category)
#            for category in movie_reviews.categories()
#            for fileid in movie_reviews.fileids(category)]
#
# reviews=["".join(review) for review,category in documents]
# labels=[category for (review,category) in documents]
#
# stopwords_list = set(stopwords.words('english'))
#
# def remove_stop_words(text):
#     word_tokens=word_tokenize(text)
#     filtered_text=[word for word in word_tokens if word.lower() not in stopwords_list]
#     return "".join(filtered_text)
#
# reviews_nostopword=[remove_stop_words(review) for review in reviews]
#
# Lemmatizer=WordNetLemmatizer()
# def lemmatize_text(text):
#     word_tokens=word_tokenize(text)
#     filtered_text=[Lemmatizer.lemmatize(word) for word in word_tokens]
#     return "".join(filtered_text)
#
# reviews_lemmatized=[lemmatize_text(review) for review in reviews_nostopword]
#
# print(len(reviews))
#

import nltk
from nltk.corpus import movie_reviews
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer


# Load the movie reviews data
documents = [(list(movie_reviews.words(fileid)), category)
             for category in movie_reviews.categories()
             for fileid in movie_reviews.fileids(category)]
print(documents)
print(movie_reviews.categories())
# Separate text and labels
reviews = [" ".join(review) for review, category in documents]
labels = [category for (review, category) in documents]

total_reviews = len(reviews)
print(f"Total number of reviews in the dataset: {total_reviews}\n")

print("Positive label = ",labels.count('pos'))
print("Negative label = ",labels.count('neg'))

# Define stop word removal function
stop_words = set(stopwords.words('english'))  # Load stop words
def remove_stop_words(text):
    words_in_tokens = word_tokenize(text)
    filtered_text = [word for word in words_in_tokens if word.lower() not in stop_words]
    return ' '.join(filtered_text)

# Remove stop words from reviews
reviews_no_stopwords = [remove_stop_words(review) for review in reviews]

# Initialize the WordNetLemmatizer
lemmatizer = WordNetLemmatizer()
l=['and','the','it','to','you']
stop_words.union(l)
def lemmatize_text(text):
    word_tokens = word_tokenize(text)
    lemmatized_text = [lemmatizer.lemmatize(word) for word in word_tokens]
    return " ".join(lemmatized_text)

# Apply lemmatization to the reviews
reviews_lemmatized = [lemmatize_text(review) for review in reviews_no_stopwords]

# Initialize the lemmatizer
lemmatizer = WordNetLemmatizer()

print(reviews_lemmatized)


# print("First 5 labels are")

####  First 5 display
# for i in range(0,5):
#     print(labels[i],"  -  ",reviews[i])
#     print('\t\t\t----------------------------')


print(f'Review {1} Before :\n{reviews[0]}\n')
print(f'Review {1} After :\n{reviews_no_stopwords[0]}\n')

import matplotlib.pyplot as plt
from wordcloud import WordCloud
text = " ".join(reviews_lemmatized)

wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)

plt.figure(figsize=(10, 5))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.show()


original_lengths = [len(word_tokenize(review)) for review in reviews]
processed_lengths = [len(word_tokenize(review)) for review in reviews_lemmatized]

avg_original_length = sum(original_lengths) / len(original_lengths)
avg_processed_length = sum(processed_lengths) / len(processed_lengths)

print(f"Average review length (original): {avg_original_length} words")
print(f"Average review length (processed): {avg_processed_length} words")

plt.figure(figsize=(12, 6))

#  original
plt.subplot(1, 2, 1)
plt.hist(original_lengths, bins=30, color='orange', alpha=0.7)
plt.title(" Original")
plt.xlabel("Number of Words")
plt.ylabel("Frequency")

plt.subplot(1, 2, 2)
plt.hist(processed_lengths, bins=30, color='red', alpha=0.7)   # alpha is traspancy
plt.title("Processed")
plt.xlabel("Number of Words")
plt.ylabel("Frequency")
plt.show()
