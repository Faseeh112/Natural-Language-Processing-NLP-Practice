        ##### Frame
import cv2
import os
import csv

# Function to extract frames and collect video metadata
def extract_frames(video_path, num_frames, output_dir):
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"Error: Could not open video {video_path}")
        return None

    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    print(f"Processing video: {video_path}, Total frames: {total_frames}, Resolution: {width}x{height}, Extracting: {num_frames} frames")

    # Extract and save frames
    frame_interval = max(1, total_frames // num_frames)
    for i in range(num_frames):
        cap.set(cv2.CAP_PROP_POS_FRAMES, i * frame_interval)
        ret, frame = cap.read()
        if ret:
            os.makedirs(output_dir, exist_ok=True)
            frame_path = os.path.join(output_dir, f"frame_{i}.jpg")
            cv2.imwrite(frame_path, frame)
        else:
            print(f"Warning: Failed to read frame {i} from {video_path}")

    cap.release()
    print(f"Frames saved to: {output_dir}")
    return {"video_path": video_path, "frame_count": total_frames, "width": width, "height": height}

# Function to process all videos and save metadata to a CSV
def process_videos_and_save_csv(video_folder, num_frames, output_root, csv_filename):
    metadata_list = []

    for dirpath, _, filenames in os.walk(video_folder):
        for file in filenames:
            if file.lower().endswith(('.mp4', '.avi', '.mov', '.mkv')):
                video_path = os.path.join(dirpath, file)
                relative_path = os.path.relpath(dirpath, video_folder)
                output_dir = os.path.join(output_root, relative_path, os.path.splitext(file)[0])

                metadata = extract_frames(video_path, num_frames, output_dir)
                if metadata:
                    metadata_list.append(metadata)

    # Save metadata to a CSV file
    csv_path = os.path.join(output_root, csv_filename)
    with open(csv_path, mode='w', newline='') as csvfile:
        fieldnames = ["video_path", "frame_count", "width", "height"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(metadata_list)

    print(f"Metadata saved to CSV: {"C:\Downloads"}")

# Main configuration
video_folder = r"C:\Users\Faseeh-Ur-Rehman\Downloads\NExTVideo"  # Path to videos folder
output_root = os.getcwd()  # Save frames and CSV in the same directory as the script
num_frames = 1  # Number of frames to extract per video
csv_filename = "test.csv"  # Name of the CSV file to save metadata

# Process videos and generate CSV
process_videos_and_save_csv(video_folder, num_frames, output_root, csv_filename)




        ###########image
import os
import csv
import tensorflow as tf
from tensorflow.keras.applications import ResNet50
from tensorflow.keras.applications.resnet50 import preprocess_input
from tensorflow.keras.preprocessing import image
import numpy as np

# Load a pre-trained ResNet50 model without the top classification layer
model = ResNet50(weights='imagenet', include_top=False, pooling='avg')

# Function to process a single image and generate its embedding
def process_image(image_path):
    img = image.load_img(image_path, target_size=(224, 224))  # Resize to 224x224
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)  # Add batch dimension
    img_array = preprocess_input(img_array)  # Normalize for ResNet50
    embedding = model.predict(img_array).flatten()  # Generate embedding and flatten
    return embedding

# Function to process all images in nested folders
def process_folder(folder_path):
    embeddings = []  # List to store embeddings and file details
    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.lower().endswith(('png', 'jpg', 'jpeg')):  # Process only image files
                image_path = os.path.join(root, file)
                try:
                    embedding = process_image(image_path)
                    folder_name = os.path.basename(root)  # Get the folder name
                    picture_id = os.path.splitext(file)[0]  # Get the file name without extension
                    embeddings.append([folder_name, picture_id] + embedding.tolist())  # Add folder name and picture ID
                except Exception as e:
                    print(f"Error processing {image_path}: {e}")
    return embeddings

# Set your root folder path
root_folder = r'C:\Users\Faseeh-Ur-Rehman\PycharmProjects\PythonProject\NLP\Project\NExTVideo'  # Update with your folder path

# Process all images and generate embeddings
image_embeddings = process_folder(root_folder)

# Save embeddings to a CSV file
csv_file = 'image_embeddings.csv'
with open(csv_file, mode='w', newline='') as file:
    writer = csv.writer(file)
    # Write header: folder_name, picture_id, embedding dimensions
    header = ['folder_name', 'picture_id'] + [f'feature_{i}' for i in range(len(image_embeddings[0]) - 2)]
    writer.writerow(header)
    # Write each image embedding
    writer.writerows(image_embeddings)

print(f"Processed {len(image_embeddings)} images. Embeddings saved to '{csv_file}'.")







        ############ Prepocess
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk import pos_tag
import pandas as pd
import re
nltk.download('tagsets')

# Ensure necessary NLTK data is downloaded
def download_nltk_resources():
    resources = [
        'punkt',
        'stopwords',
        'wordnet',
        # 'averaged_perceptron_tagger'
        'averaged_perceptron_tagger_eng'
    ]
    for resource in resources:
        try:
            nltk.data.find(f'taggers/{resource}')
        except LookupError:
            nltk.download(resource)

# Call the function to download resources
download_nltk_resources()

def preprocess_text_with_pos(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    tokens = word_tokenize(text)
    stop_words = set(stopwords.words('english'))
    tokens = [word for word in tokens if word not in stop_words]
    lemmatizer = WordNetLemmatizer()
    tokens = [lemmatizer.lemmatize(word) for word in tokens]
    pos_tags = pos_tag(tokens)
    return ' '.join(tokens), pos_tags

# Load the dataset
df = pd.read_csv('train.csv')

# Check for 'question' column
if 'question' not in df.columns:
    raise ValueError("The CSV file must have a 'question' column.")

df[['processed_question', 'pos_tags']] = df['question'].apply(lambda x: pd.Series(preprocess_text_with_pos(str(x))))

print(df.head())


################3
import numpy as np
from gensim.models import Word2Vec
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import pandas as pd

# Load your data
data = pd.read_csv("train.csv") # Assuming you have your data loaded here

# Preprocessing function (tokenize, remove stopwords, and lemmatize)
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))


def preprocess_text(text):
    processed_words=[]
    for tex in text:
        tex = tex.lower()
        words = word_tokenize(tex)
        proc = [lemmatizer.lemmatize(word) for word in words if word not in stop_words and word.isalnum()]
        processed_words.append(proc)
    return processed_words

for col in ['question', 'a0', 'a1', 'a2', 'a3', 'a4']:
    # data[col] = data[col].apply(preprocess_text)
    data[col] = preprocess_text(data[col])

sentences = data[['question', 'a0', 'a1', 'a2', 'a3', 'a4']].values.tolist()
flattened_sentences = [item for sublist in sentences for item in sublist]

# Step 2: Train the Word2Vec model
word2vec_model = Word2Vec(flattened_sentences, vector_size=100, window=5, min_count=1, workers=4)

# Step 3: Generate word vectors for each column
def get_sentence_vector(sentence, model):
    vectors = [model.wv[word] for word in sentence if word in model.wv]
    if vectors:
        return np.mean(vectors, axis=0)  # Average word vectors
    else:
        return np.zeros(model.vector_size)  # Return zero vector if no word in the model

for col in ['question', 'a0', 'a1', 'a2', 'a3', 'a4','type']:
# for col in ['type']:
    data[f'{col}_vector'] = data[col].apply(lambda x: get_sentence_vector(x, word2vec_model))

data.to_csv('train_emb.csv')

##### Convert only 1 column of answer
import pandas as pd

data = pd.read_csv("train_emb.csv")
ans = []

X = data[['a0', 'a1', 'a2', 'a3', 'a4']]
Y = data['answer']  # Target column

for i in range(len(Y)):
    ans.append([X.iloc[i, Y[i]]])  # Correct row-column indexing

print(pd.DataFrame(ans))

data['answer']=ans
data.drop(['a0', 'a1','a2','a3','a4'], axis=1, inplace=True)
data.to_csv('train_emb_1.csv')

        ####################### Combine csv
import pandas as pd
train_emb_df = pd.read_csv('train_emb_1.csv')
image_embeddings_df = pd.read_csv('image_embeddings.csv')
combined_df = pd.merge(image_embeddings_df, train_emb_df, on='video', how='inner')
combined_df.to_csv('combined.csv', index=False)
print("CSV files combined successfully!")

############# Transformer apply

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import tensorflow as tf
from tensorflow.keras import layers, models
import ast  # To safely evaluate stringified arrays

# Load the raw data
data = pd.read_csv('combined.csv')

# Show the first few rows to inspect the structure
print("First few rows of the raw data:")
print(data.head())

# Check for missing values in each column
print("Missing values in each column:")
print(data.isnull().sum())

# Check data types
print("Data types of each column:")
print(data.dtypes)

# Check columns in the dataset to ensure we have 'answer'
print("Columns in the dataset:")
print(data.columns)

# Separate features (X) and target (y)
X = data.drop(columns=['answer'])
y = data['answer']

# Convert features to numeric, coercing errors to NaN
X = X.apply(pd.to_numeric, errors='coerce')

# Convert the target variable 'y' to numeric if it contains non-numeric data
y = y.apply(lambda x: np.nan if isinstance(x, str) and x.strip() == '' else pd.to_numeric(x, errors='coerce'))

# Check for missing values after conversion
print("Missing values after conversion:")
print(X.isnull().sum())

# Fill missing values in features with the mean of each column
X_filled = X.fillna(X.mean())

# Fill missing values in target variable 'y' with the median
y_filled = y.fillna(y.median())

# Ensure the dataset is not empty
if X_filled.empty or y_filled.empty:
    print("The dataset is empty after cleaning. Please check the data preprocessing steps.")
    exit()

# Now the data is cleaned and ready for scaling
print("Shape of cleaned features:", X_filled.shape)

# Normalize the features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_filled)

# Split the data into training and validation sets
X_train, X_val, y_train, y_val = train_test_split(X_scaled, y_filled, test_size=0.2, random_state=42)

# Convert to numpy arrays
X_train = np.array(X_train, dtype=np.float32)
X_val = np.array(X_val, dtype=np.float32)
y_train = np.array(y_train, dtype=np.float32)
y_val = np.array(y_val, dtype=np.float32)

# Reshape input data to add a time-step dimension, making it compatible with transformers
X_train = np.expand_dims(X_train, axis=-1)  # Adding sequence length of 1 (for non-sequential data)
X_val = np.expand_dims(X_val, axis=-1)

# Define the Transformer model
def build_transformer_model(input_dim, model_dim, num_heads, num_layers, output_dim):
    inputs = tf.keras.Input(shape=(input_dim, 1))  # input shape (batch_size, input_dim, 1)

    # Transformer Encoder
    x = layers.Dense(model_dim)(inputs)  # Project input to model dimension

    # Transformer layers
    for _ in range(num_layers):
        # Multi-head self-attention
        attention_output = layers.MultiHeadAttention(num_heads=num_heads, key_dim=model_dim)(x, x)
        x = layers.Add()([x, attention_output])
        x = layers.LayerNormalization()(x)

        # Feed-forward network
        ffn_output = layers.Dense(model_dim, activation='relu')(x)
        ffn_output = layers.Dense(model_dim)(ffn_output)
        x = layers.Add()([x, ffn_output])
        x = layers.LayerNormalization()(x)

    # Global average pooling and output layer
    x = layers.GlobalAveragePooling1D()(x)
    outputs = layers.Dense(output_dim)(x)

    model = tf.keras.Model(inputs, outputs)
    return model

# Hyperparameters
input_dim = X_train.shape[1]  # Number of features (input_dim, not sequence length)
model_dim = 64
num_heads = 4
num_layers = 2
output_dim = 1

# Build the model
model = build_transformer_model(input_dim, model_dim, num_heads, num_layers, output_dim)

# Compile the model
model.compile(optimizer='adam', loss='mse', metrics=['mae'])

# Train the model
history = model.fit(
    X_train, y_train,
    validation_data=(X_val, y_val),
    epochs=1000,
    batch_size=32
)

# Evaluate the model
val_loss, val_mae = model.evaluate(X_val, y_val)
print(f'Validation Loss: {val_loss:.4f}, Validation MAE: {val_mae:.4f}')
