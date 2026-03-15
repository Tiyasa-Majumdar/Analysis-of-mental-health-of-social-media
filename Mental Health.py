import tweepy
import pandas as pd
import numpy as np
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from gensim.models import Word2Vec
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

# Step 1: Twitter API Authentication
def twitter_api_auth(consumer_key, consumer_secret, access_token, access_token_secret):
    auth = tweepy.OAuth1UserHandler(consumer_key, consumer_secret, access_token, access_token_secret)
    api = tweepy.API(auth)
    return api

# Step 2: Data Collection
def collect_tweets(api, keywords, count=1000):
    tweets = []
    for keyword in keywords:
        for tweet in tweepy.Cursor(api.search, q=keyword, lang="en").items(count):
            tweets.append(tweet.text)
    return tweets

# Step 3: Data Preprocessing
def preprocess_tweets(tweets):
    nltk.download('punkt', quiet=True)
    nltk.download('stopwords', quiet=True)
    stop_words = set(stopwords.words('english'))
    
    processed_tweets = []
    for tweet in tweets:
        # Tokenization
        tokens = word_tokenize(tweet.lower())
        # Remove stopwords and non-alphabetic tokens
        filtered_tokens = [word for word in tokens if word.isalpha() and word not in stop_words]
        processed_tweets.append(filtered_tokens)
    return processed_tweets

# Step 4: Feature Extraction using Word2Vec
def extract_features(processed_tweets):
    model = Word2Vec(sentences=processed_tweets, vector_size=100, window=5, min_count=1, workers=4)
    tweet_vectors = []
    for tweet in processed_tweets:
        if len(tweet) > 0:
            vector = np.mean([model.wv[word] for word in tweet if word in model.wv], axis=0)
        else:
            vector = np.zeros(model.vector_size)  # Use a zero vector for empty tweets
        tweet_vectors.append(vector)
    return np.array(tweet_vectors)

# Step 5: Clustering using KMeans
def cluster_tweets(tweet_vectors, n_clusters=2):
    kmeans = KMeans(n_clusters=n_clusters)
    kmeans.fit(tweet_vectors)
    return kmeans.labels_

# Step 6: Visualization of Clusters
def visualize_clusters(tweet_vectors, labels):
    pca = PCA(n_components=2)
    reduced_data = pca.fit_transform(tweet_vectors)
    plt.scatter(reduced_data[:, 0], reduced_data[:, 1], c=labels, cmap='viridis')
    plt.title('Tweet Clusters Visualization')
    plt.xlabel('PCA Component 1')
    plt.ylabel('PCA Component 2')
    plt.show()

# Main Function
if _name_ == "_main_":
    # Twitter API credentials
    consumer_key = 'YOUR_CONSUMER_KEY'
    consumer_secret = 'YOUR_CONSUMER_SECRET'
    access_token = 'YOUR_ACCESS_TOKEN'
    access_token_secret = 'YOUR_ACCESS_TOKEN_SECRET'
    
    # Authenticate to Twitter
    api = twitter_api_auth(consumer_key, consumer_secret, access_token, access_token_secret)
    
    # Collect tweets
    keywords = ['#anxiety', '#bipolar', '#depression', '#stress']
    tweets = collect_tweets(api, keywords, count=1000)
    
    # Preprocess tweets
    processed_tweets = preprocess_tweets(tweets)
    
    # Extract features
    tweet_vectors = extract_features(processed_tweets)
    
    # Cluster tweets
    labels = cluster_tweets(tweet_vectors, n_clusters=2)
    
    # Visualize clusters
    visualize_clusters(tweet_vectors, labels)
import tweepy
import pandas as pd
import numpy as np
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from gensim.models import Word2Vec
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

# Step 1: Twitter API Authentication
def twitter_api_auth(consumer_key, consumer_secret, access_token, access_token_secret):
    auth = tweepy.OAuth1UserHandler(consumer_key, consumer_secret, access_token, access_token_secret)
    api = tweepy.API(auth)
    return api

# Step 2: Data Collection
def collect_tweets(api, keywords, count=1000):
    tweets = []
    for keyword in keywords:
        for tweet in tweepy.Cursor(api.search, q=keyword, lang="en").items(count):
            tweets.append(tweet.text)
    return tweets

# Step 3: Data Preprocessing
def preprocess_tweets(tweets):
    nltk.download('punkt', quiet=True)
    nltk.download('stopwords', quiet=True)
    stop_words = set(stopwords.words('english'))
    
    processed_tweets = []
    for tweet in tweets:
        # Tokenization
        tokens = word_tokenize(tweet.lower())
        # Remove stopwords and non-alphabetic tokens
        filtered_tokens = [word for word in tokens if word.isalpha() and word not in stop_words]
        processed_tweets.append(filtered_tokens)
    return processed_tweets

# Step 4: Feature Extraction using Word2Vec
def extract_features(processed_tweets):
    model = Word2Vec(sentences=processed_tweets, vector_size=100, window=5, min_count=1, workers=4)
    tweet_vectors = []
    for tweet in processed_tweets:
        if len(tweet) > 0:
            vector = np.mean([model.wv[word] for word in tweet if word in model.wv], axis=0)
        else:
            vector = np.zeros(model.vector_size)  # Use a zero vector for empty tweets
        tweet_vectors.append(vector)
    return np.array(tweet_vectors)

# Step 5: Clustering using KMeans
def cluster_tweets(tweet_vectors, n_clusters=2):
    kmeans = KMeans(n_clusters=n_clusters)
    kmeans.fit(tweet_vectors)
    return kmeans.labels_

# Step 6: Visualization of Clusters
def visualize_clusters(tweet_vectors, labels):
    pca = PCA(n_components=2)
    reduced_data = pca.fit_transform(tweet_vectors)
    plt.scatter(reduced_data[:, 0], reduced_data[:, 1], c=labels, cmap='viridis')
    plt.title('Tweet Clusters Visualization')
    plt.xlabel('PCA Component 1')
    plt.ylabel('PCA Component 2')
    plt.show()

# Main Function
if _name_ == "_main_":
    # Twitter API credentials
    consumer_key = 'YOUR_CONSUMER_KEY'
    consumer_secret = 'YOUR_CONSUMER_SECRET'
    access_token = 'YOUR_ACCESS_TOKEN'
    access_token_secret = 'YOUR_ACCESS_TOKEN_SECRET'
    
    # Authenticate to Twitter
    api = twitter_api_auth(consumer_key, consumer_secret, access_token, access_token_secret)
    
    # Collect tweets
    keywords = ['#anxiety', '#bipolar', '#depression', '#stress']
    tweets = collect_tweets(api, keywords, count=1000)
    
    # Preprocess tweets
    processed_tweets = preprocess_tweets(tweets)
    
    # Extract features
    tweet_vectors = extract_features(processed_tweets)
    
    # Cluster tweets
    labels = cluster_tweets(tweet_vectors, n_clusters=2)
    
    # Visualize clusters
    visualize_clusters(tweet_vectors, labels)
import tweepy
import pandas as pd
import numpy as np
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from gensim.models import Word2Vec
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

# Step 1: Twitter API Authentication
def twitter_api_auth(consumer_key, consumer_secret, access_token, access_token_secret):
    auth = tweepy.OAuth1UserHandler(consumer_key, consumer_secret, access_token, access_token_secret)
    api = tweepy.API(auth)
    return api

# Step 2: Data Collection
def collect_tweets(api, keywords, count=1000):
    tweets = []
    for keyword in keywords:
        for tweet in tweepy.Cursor(api.search, q=keyword, lang="en").items(count):
            tweets.append(tweet.text)
    return tweets

# Step 3: Data Preprocessing
def preprocess_tweets(tweets):
    nltk.download('punkt', quiet=True)
    nltk.download('stopwords', quiet=True)
    stop_words = set(stopwords.words('english'))
    
    processed_tweets = []
    for tweet in tweets:
        # Tokenization
        tokens = word_tokenize(tweet.lower())
        # Remove stopwords and non-alphabetic tokens
        filtered_tokens = [word for word in tokens if word.isalpha() and word not in stop_words]
        processed_tweets.append(filtered_tokens)
    return processed_tweets

# Step 4: Feature Extraction using Word2Vec
def extract_features(processed_tweets):
    model = Word2Vec(sentences=processed_tweets, vector_size=100, window=5, min_count=1, workers=4)
    tweet_vectors = []
    for tweet in processed_tweets:
        if len(tweet) > 0:
            vector = np.mean([model.wv[word] for word in tweet if word in model.wv], axis=0)
        else:
            vector = np.zeros(model.vector_size)  # Use a zero vector for empty tweets
        tweet_vectors.append(vector)
    return np.array(tweet_vectors)

# Step 5: Clustering using KMeans
def cluster_tweets(tweet_vectors, n_clusters=2):
    kmeans = KMeans(n_clusters=n_clusters)
    kmeans.fit(tweet_vectors)
    return kmeans.labels_

# Step 6: Visualization of Clusters
def visualize_clusters(tweet_vectors, labels):
    pca = PCA(n_components=2)
    reduced_data = pca.fit_transform(tweet_vectors)
    plt.scatter(reduced_data[:, 0], reduced_data[:, 1], c=labels, cmap='viridis')
    plt.title('Tweet Clusters Visualization')
    plt.xlabel('PCA Component 1')
    plt.ylabel('PCA Component 2')
    plt.show()

# Main Function
if _name_ == "_main_":
    # Twitter API credentials
    consumer_key = 'YOUR_CONSUMER_KEY'
    consumer_secret = 'YOUR_CONSUMER_SECRET'
    access_token = 'YOUR_ACCESS_TOKEN'
    access_token_secret = 'YOUR_ACCESS_TOKEN_SECRET'
    
    # Authenticate to Twitter
    api = twitter_api_auth(consumer_key, consumer_secret, access_token, access_token_secret)
    
    # Collect tweets
    keywords = ['#anxiety', '#bipolar', '#depression', '#stress']
    tweets = collect_tweets(api, keywords, count=1000)
    
    # Preprocess tweets
    processed_tweets = preprocess_tweets(tweets)
    
    # Extract features
    tweet_vectors = extract_features(processed_tweets)
    
    # Cluster tweets
    labels = cluster_tweets(tweet_vectors, n_clusters=2)
    
    # Visualize clusters
    visualize_clusters(tweet_vectors, labels)