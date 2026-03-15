# Import Libraries
import pandas as pd
import numpy as np
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from gensim.models import Word2Vec
import matplotlib.pyplot as plt
import skfuzzy as fuzz
from skfuzzy.cluster import cmeans
from nltk.stem import WordNetLemmatizer

# Initialize NLTK Resources
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

# -------------------------
# STEP 1: LOAD REAL DATASET
# -------------------------
# Replace the path with the actual location of your dataset
file_path = "path/to/clean_d_tweets.csv"

# Load Dataset
df = pd.read_csv(file_path)

# Display the first few rows of the dataset
print("Dataset Preview:")
print(df.head())

# Check if required columns are available
required_columns = ['user', 'tweets', 'tweet_count', 'avg_tweet_time', 'retweet_count']
if not all(col in df.columns for col in required_columns):
    raise ValueError(f"Dataset must contain columns: {', '.join(required_columns)}.")

# -------------------------
# STEP 2: HANDLE MISSING DATA
# -------------------------
# Drop rows with missing values in essential columns
df = df.dropna(subset=required_columns)

# -------------------------
# STEP 3: TEXT PREPROCESSING
# -------------------------
stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

def preprocess(text):
    tokens = word_tokenize(str(text).lower())
    tokens = [lemmatizer.lemmatize(word) for word in tokens if word.isalnum() and word not in stop_words]
    return tokens

df['processed_tweets'] = df['tweets'].apply(preprocess)

# -------------------------
# STEP 4: WORD2VEC EMBEDDING
# -------------------------
# Train Word2Vec Model
model = Word2Vec(sentences=df['processed_tweets'], vector_size=100, window=5, min_count=1, workers=4)

# Generate Average Word2Vec Vector for Each User
def get_vector(tokens):
    return np.mean([model.wv[word] for word in tokens if word in model.wv.key_to_index], axis=0)

df['vector'] = df['processed_tweets'].apply(get_vector)

# Remove rows with NaN vectors (caused by empty or irrelevant tweets)
df = df.dropna(subset=['vector'])

# -------------------------
# STEP 5: FEATURE ENGINEERING
# -------------------------
# Structural Features (Word2Vec)
X_structural = np.vstack(df['vector'].values)

# Behavioral Features
behavioral_features = ['tweet_count', 'avg_tweet_time', 'retweet_count']
scaler = StandardScaler()
X_behavioral = scaler.fit_transform(df[behavioral_features])

# Combine Both Features
X_combined = np.hstack([X_structural, X_behavioral])
print("Combined Feature Matrix Shape:", X_combined.shape)

# -------------------------
# STEP 6: FUZZY C-MEANS CLUSTERING
# -------------------------
# Define number of clusters
n_clusters = 2  # Normal and At-Risk

# Perform Fuzzy C-Means Clustering
cntr, u, _, _, _, _, _ = cmeans(
    X_combined.T, n_clusters, 2, error=0.005, maxiter=1000, init=None
)

# Assign Cluster Labels
cluster_labels = np.argmax(u, axis=0)
df['cluster'] = cluster_labels

# Assign Membership Probabilities
df['cluster_prob_normal'] = u[0]
df['cluster_prob_at_risk'] = u[1]

# Display Results with Probabilities
print("\nCluster Results with Probabilities:")
print(df[['user', 'tweets', 'cluster', 'cluster_prob_normal', 'cluster_prob_at_risk']])

# -------------------------
# STEP 7: VISUALIZATION
# -------------------------
# Reduce Dimensionality using PCA for Visualization
pca = PCA(n_components=2)
reduced_data = pca.fit_transform(X_combined)

# Plot the Clusters
plt.figure(figsize=(10, 6))
plt.scatter(reduced_data[:, 0], reduced_data[:, 1], c=df['cluster'], cmap='viridis')
for i, txt in enumerate(df['user']):
    plt.annotate(txt, (reduced_data[i, 0], reduced_data[i, 1]))
plt.title('Fuzzy C-Means User Clusters with Structural + Behavioral Features')
plt.xlabel('PCA Component 1')
plt.ylabel('PCA Component 2')
plt.colorbar(label='Cluster')
plt.show()

# -------------------------
# STEP 8: INTERPRETATION
# -------------------------
print("\nUsers in At-Risk Cluster:")
at_risk_users = df[df['cluster'] == 1]
print(at_risk_users[['user', 'tweets', 'cluster_prob_at_risk']])

print("\nUsers in Normal Cluster:")
normal_users = df[df['cluster'] == 0]
print(normal_users[['user', 'tweets', 'cluster_prob_normal']])