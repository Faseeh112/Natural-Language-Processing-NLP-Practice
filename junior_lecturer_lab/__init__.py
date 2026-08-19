import nltk
from nltk.corpus import gutenberg
# Download necessary resources
nltk.download('punkt')
nltk.download('gutenberg')
print(gutenberg.fileids())
# Load the Gutenberg text
text = gutenberg.raw('melville-moby_dick.txt')
# Tokenize into sentences and words
sentence_tokens = nltk.sent_tokenize(text)
word_tokens = nltk.word_tokenize(text)
# Count sentences, words, and paragraphs
num_sentences = len(sentence_tokens)
# Print the first 5 sentences and words
print("First 5 Sentences:", sentence_tokens[:5])
print("First 5 Words:", word_tokens[:5])
num_words = len(word_tokens)
num_paragraphs = text.count('\n\n')
print(f"Total Sentences: {num_sentences}")
print(f"Total Words: {num_words}")
print(f"Total Paragraphs: {num_paragraphs}")

# LAB2

import nltk
from nltk import pos_tag
from nltk.corpus import movie_reviews
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
# Download required nltk datasets
nltk.download('movie_reviews')
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

# Load the movie reviews data
documents = [(list(movie_reviews.words(fileid)), category)
             for category in movie_reviews.categories()
             for fileid in movie_reviews.fileids(category)]

# Separate text and labels
reviews = [" ".join(review) for review, category in documents]
labels = [category for (review, category) in documents]

for i in range(2):
    print(f"Review {i + 1}: {reviews[i]}\n")
    print(f"Label: {labels[i]}\n")
    print("=" * 80)
# Get the list of stop words
stop_words = set(stopwords.words('english'))

def remove_stop_words(text):
    word_tokens = word_tokenize(text)
    filtered_text = [word for word in word_tokens if word.lower() not in stop_words]
    return " ".join(filtered_text)

# Apply stop word removal to all reviews
reviews_no_stopwords = [remove_stop_words(review) for review in reviews]
# Initialize the WordNetLemmatizer
lemmatizer = WordNetLemmatizer()
def lemmatize_text(text):
    word_tokens = word_tokenize(text)
    lemmatized_text = [lemmatizer.lemmatize(word) for word in word_tokens]
    return " ".join(lemmatized_text)

# Apply lemmatization to the reviews
reviews_lemmatized = [lemmatize_text(review) for review in reviews_no_stopwords]
# Display the first few processed reviews
for i in range(2):
    print(f"Original Review {i + 1}:\n{reviews[i]}\n")
    print(f"Processed Review {i + 1}:\n{reviews_lemmatized[i]}\n")
    print("=" * 100)

1

import nltk
from nltk.corpus import movie_reviews
from collections import Counter
# Ensure you have the movie_reviews corpus downloaded
nltk.download('movie_reviews')
# 1. Print the total number of reviews in the dataset
total_reviews = len(movie_reviews.fileids())
print(f"Total number of reviews: {total_reviews}")

# 2. Print the distribution of positive and negative reviews in the dataset
positive_reviews = [fileid for fileid in movie_reviews.fileids() if fileid.startswith('pos')]
negative_reviews = [fileid for fileid in movie_reviews.fileids() if fileid.startswith('neg')]

distribution = Counter({'positive': len(positive_reviews), 'negative': len(negative_reviews)})
print(f"Distribution of reviews: {distribution}")

# 3. Display the first 5 reviews along with their corresponding labels
for fileid in movie_reviews.fileids()[:5]:
    label = 'positive' if fileid.startswith('pos') else 'negative'
    review = movie_reviews.raw(fileid)
    print(f"Label: {label}\nReview: {review[:200]}...\n")  # Displaying only the first 200 characters of each review
2
import nltk
from nltk.corpus import movie_reviews
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import string

# Ensure you have the necessary NLTK resources
nltk.download('punkt')
nltk.download('stopwords')

# Load NLTK's default English stop words
default_stop_words = set(stopwords.words('english'))

# 1. Add additional stop words
additional_stop_words = {"film","two", "movie", "one", "like", "just"}
custom_stop_words = default_stop_words.union(additional_stop_words)

# Function to process reviews
def process_reviews(reviews, stop_words):
    processed_reviews = []
    for review in reviews:
        # Tokenize and remove punctuation
        tokens = word_tokenize(review)
        tokens = [word.lower() for word in tokens if word.isalpha()]  # Keep only alphabetic tokens
        # Remove stop words
        filtered_tokens = [word for word in tokens if word not in stop_words]
        processed_reviews.append(filtered_tokens)
    return processed_reviews

# Original reviews
reviews = [movie_reviews.raw(fileid) for fileid in movie_reviews.fileids()]

# 2. Process reviews with the original stop words
processed_original = process_reviews(reviews, default_stop_words)

# Process reviews with the custom stop words
processed_custom = process_reviews(reviews, custom_stop_words)

# 3. Compare the processed output
print("Processed Reviews (Original Stop Words) - First 5:")
for i in range(5):
    print(processed_original[i][:10])  # Display first 10 tokens

print("\nProcessed Reviews (Custom Stop Words) - First 5:")
for i in range(5):
    print(processed_custom[i][:10])  # Display first 10 tokens
3
#Stemming is faster and simpler but can produce non-words and lacks context awareness.
#Lemmatization is more accurate and context-sensitive, resulting in valid dictionary forms but is computationally more intensive.
import nltk
from nltk.corpus import movie_reviews
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
from nltk.stem import WordNetLemmatizer

# Ensure you have the necessary NLTK resources
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

# Load NLTK's default English stop words
default_stop_words = set(stopwords.words('english'))

# Additional stop words
additional_stop_words = {"film", "movie", "one", "like", "just"}
custom_stop_words = default_stop_words.union(additional_stop_words)

# Function to process reviews and remove stop words
def process_reviews(reviews, stop_words):
    processed_reviews = []
    for review in reviews:
        tokens = word_tokenize(review)
        tokens = [word.lower() for word in tokens if word.isalpha()]
        filtered_tokens = [word for word in tokens if word not in stop_words]
        processed_reviews.append(filtered_tokens)
    return processed_reviews

# Function for stemming and lemmatization
def apply_stemming_lemmatization(reviews):
    stemmer = PorterStemmer()
    lemmatizer = WordNetLemmatizer()
    stemmed_reviews = []
    lemmatized_reviews = []

    for review in reviews:
        stemmed = [stemmer.stem(word) for word in review]
        lemmatized = [lemmatizer.lemmatize(word) for word in review]
        stemmed_reviews.append(stemmed)
        lemmatized_reviews.append(lemmatized)

    return stemmed_reviews, lemmatized_reviews

# Load original reviews
reviews = [movie_reviews.raw(fileid) for fileid in movie_reviews.fileids()]

# Process reviews to remove stop words
processed_reviews = process_reviews(reviews, custom_stop_words)

# Apply stemming and lemmatization
stemmed_reviews, lemmatized_reviews = apply_stemming_lemmatization(processed_reviews)

# Compare outputs for the first 5 reviews
print("Comparison of Stemming and Lemmatization - First 5 Reviews:\n")
for i in range(5):
    print(f"Original Review {i+1} (after stop word removal):")
    print("Stemmed:", stemmed_reviews[i])
    print("Lemmatized:", lemmatized_reviews[i])
    print("-" * 50)
# 4
import nltk
from nltk.corpus import movie_reviews
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# Ensure you have the necessary NLTK resources
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

# Load NLTK's default English stop words
default_stop_words = set(stopwords.words('english'))
additional_stop_words = {"film", "movie", "one", "like", "just"}
custom_stop_words = default_stop_words.union(additional_stop_words)

# Function to process reviews and remove stop words
def process_reviews(reviews, stop_words):
    lemmatizer = WordNetLemmatizer()
    processed_reviews = []
    for review in reviews:
        tokens = word_tokenize(review)
        tokens = [word.lower() for word in tokens if word.isalpha()]
        filtered_tokens = [lemmatizer.lemmatize(word) for word in tokens if word not in stop_words]
        processed_reviews.extend(filtered_tokens)  # Flatten the list
    return processed_reviews

# Load original reviews
reviews = [movie_reviews.raw(fileid) for fileid in movie_reviews.fileids()]

# Process reviews to remove stop words and apply lemmatization
processed_reviews = process_reviews(reviews, custom_stop_words)

# Create a word cloud
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(' '.join(processed_reviews))

# Display the word cloud
plt.figure(figsize=(10, 5))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')  # Remove axes
plt.show()
5
import nltk
from nltk.corpus import movie_reviews
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
import matplotlib.pyplot as plt

# Ensure you have the necessary NLTK resources
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

# Load NLTK's default English stop words
default_stop_words = set(stopwords.words('english'))
additional_stop_words = {"film", "movie", "one", "like", "just"}
custom_stop_words = default_stop_words.union(additional_stop_words)

# Function to process reviews and remove stop words
def process_reviews(reviews, stop_words):
    lemmatizer = WordNetLemmatizer()
    processed_reviews = []
    for review in reviews:
        tokens = word_tokenize(review)
        tokens = [word.lower() for word in tokens if word.isalpha()]
        filtered_tokens = [lemmatizer.lemmatize(word) for word in tokens if word not in stop_words]
        processed_reviews.append(filtered_tokens)  # Keep lists of tokenized reviews
    return processed_reviews

# Load original reviews
reviews = [movie_reviews.raw(fileid) for fileid in movie_reviews.fileids()]

# Calculate lengths of original reviews
original_lengths = [len(review.split()) for review in reviews]

# Process reviews to remove stop words and apply lemmatization
processed_reviews = process_reviews(reviews, custom_stop_words)
processed_lengths = [len(review) for review in processed_reviews]

# Calculate average lengths
average_original_length = sum(original_lengths) / len(original_lengths)
average_processed_length = sum(len(review) for review in processed_reviews) / len(processed_reviews)

print(f"Average Length of Original Reviews: {average_original_length:.2f} words")
print(f"Average Length of Processed Reviews: {average_processed_length:.2f} words")

# Plot histogram
plt.figure(figsize=(12, 6))

plt.subplot(1, 2, 1)
plt.hist(original_lengths, bins=20, color='blue', alpha=0.7)
plt.title('Distribution of Original Review Lengths')
plt.xlabel('Number of Words')
plt.ylabel('Frequency')

plt.subplot(1, 2, 2)
plt.hist(processed_lengths, bins=20, color='green', alpha=0.7)
plt.title('Distribution of Processed Review Lengths')
plt.xlabel('Number of Words')
plt.ylabel('Frequency')

plt.tight_layout()
plt.show()

# LAB3
# BAG OF WORDS

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer

# Step 1: Prepare the data
documents = [
    "the man has the cat",
    "the cat is black",
    "the man likes the cat"
]

# Step 2: Use CountVectorizer to create the Bag of Words representation
vectorizer = CountVectorizer()  # Create a CountVectorizer instance
bow_matrix = vectorizer.fit_transform(documents)  # Fit and transform the documents
# Step 3: Convert to an array to see the Bag of Words matrix
bow_array = bow_matrix.toarray()  # Convert sparse matrix to dense array
# Get the feature names (vocabulary)
vocab = vectorizer.get_feature_names_out()  # Get the vocabulary

# Step 4: Create a DataFrame for better visualization
bow_df = pd.DataFrame(bow_array, columns=vocab)

# Display the results
print("Bag of Words DataFrame:\n", bow_df)

# 2
# N-GRAM
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer

# Step 1: Prepare the data
documents = [
    "the man has the cat",
    "the cat is black",
    "the man likes the cat"
]

# Step 2: Use CountVectorizer to create the Bag of N-grams representation
vectorizer = CountVectorizer(ngram_range=(2, 2))  # Use bigrams (2-grams)
X = vectorizer.fit_transform(documents)

# Step 3: Convert to an array to see the Bag of N-grams matrix
ngram_array = X.toarray()

# Get the feature names (vocabulary)
vocab = vectorizer.get_feature_names_out()

# Step 4: Create a DataFrame for better visualization
ngram_df = pd.DataFrame(ngram_array, columns=vocab)

# Display the results
print("N-grams DataFrame:\n", ngram_df)
# 3
# OHE
import numpy as np
from sklearn.preprocessing import OneHotEncoder
import pandas as pd

# Sample documents
documents = ["the man has the cat"]

# Step 1: Tokenize the documents
words=documents[0].split()
# Reshape the data for OneHotEncoder
words = np.array(words).reshape(-1, 1)  # Reshape for a single feature

# Step 2: Create OneHotEncoder instance
encoder = OneHotEncoder(sparse_output=False)

# Step 3: Fit and transform the words
one_hot_encoded = encoder.fit_transform(words)

ohe_df=pd.DataFrame(one_hot_encoded,columns=encoder.categories_[0])
print('one hot encoding representation :\n',ohe_df)
# 4
# TF-IDF
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

# Step 1: Prepare the data
documents = [
    "the man has the cat",
    "the cat is black",
    "the man likes the cat"
]

# Step 2: Create a TF-IDF Vectorizer
tfidf_vectorizer = TfidfVectorizer()

# Step 3: Fit and transform the documents
tfidf_matrix = tfidf_vectorizer.fit_transform(documents)

# Step 4: Convert to an array to see the TF-IDF matrix
tfidf_array = tfidf_matrix.toarray()

# Get the feature names (vocabulary)
vocab = tfidf_vectorizer.get_feature_names_out()

# Step 5: Create a DataFrame for better visualization
tfidf_df = pd.DataFrame(tfidf_array, columns=vocab)

# Display the results
print("TF-IDF DataFrame:\n", tfidf_df)
