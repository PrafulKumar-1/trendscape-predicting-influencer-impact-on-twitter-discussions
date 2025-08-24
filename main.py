import pandas as pd
import numpy as np
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import re
import tweepy

# Download necessary NLTK data (only needs to be done once)
try:
    nltk.data.find('sentiment/vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon')

# Synthetic Twitter data (replace with actual data retrieval using Tweepy)
data = {
    'tweet_id': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'user_id': ['user1', 'user2', 'user3', 'user1', 'user4', 'user2', 'user3', 'user5', 'user1', 'user4'],
    'text': [
        'Climate change is a serious threat. #ClimateActionNow',
        'New study shows alarming rates of ice melt. #ClimateChange',
        'Renewable energy is the future! #GreenEnergy',
        'Climate change denial is dangerous. #ClimateActionNow',
        'Investing in sustainable solutions is crucial. #Sustainability',
        'The impact of climate change is already being felt. #ClimateChange',
        'Let\'s protect our planet for future generations. #GreenEnergy',
        'Extreme weather events are becoming more frequent. #ClimateChange',
        'We need urgent action on climate change. #ClimateActionNow',
        'Supporting eco-friendly businesses is important. #Sustainability'
    ],
    'retweets': [100, 50, 75, 120, 60, 80, 90, 110, 130, 70],
    'likes': [200, 100, 150, 240, 120, 160, 180, 220, 260, 140],
    'date': ['2024-01-01', '2024-01-01', '2024-01-02', '2024-01-02', '2024-01-03', '2024-01-03', '2024-01-04', '2024-01-04', '2024-01-05', '2024-01-05']
}

df = pd.DataFrame(data)

# Influencer data (synthetic)
influencer_data = {
    'user_id': ['user1', 'user2', 'user3', 'user4', 'user5'],
    'follower_count': [10000, 5000, 7500, 12000, 6000],
    'following_count': [500, 250, 375, 600, 300],
    'verified': [True, False, True, True, False]
}

influencer_df = pd.DataFrame(influencer_data)

# Merge dataframes
df = pd.merge(df, influencer_df, on='user_id', how='left')

# Text Cleaning
def clean_text(text):
    text = re.sub(r'@[A-Za-z0-9]+', '', text)  # Remove @mentions
    text = re.sub(r'#', '', text)  # Remove hashtags
    text = re.sub(r'RT[\s]+', '', text)  # Remove retweets
    text = re.sub(r'https?:\/\/\S+', '', text)  # Remove URLs
    text = re.sub(r'[^\w\s]', '', text) # Remove punctuation
    text = text.lower() # Convert to lowercase
    return text

df['cleaned_text'] = df['text'].apply(clean_text)

# Sentiment Analysis
analyzer = SentimentIntensityAnalyzer()
df['sentiment_score'] = df['cleaned_text'].apply(lambda x: analyzer.polarity_scores(x)['compound'])

# Feature Engineering
df['engagement'] = df['retweets'] + df['likes']
df['follower_ratio'] = df['follower_count'] / (df['following_count'] + 1)  # Add 1 to avoid division by zero

# One-hot encode categorical features
df['verified'] = df['verified'].astype(int)

# Define features and target
features = ['follower_count', 'follower_ratio', 'sentiment_score', 'verified']
target = 'engagement'

# Split data
X_train, X_test, y_train, y_test = train_test_split(df[features], df[target], test_size=0.2, random_state=42)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Evaluate model
y_pred = model.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
print(f"Mean Squared Error: {mse}")

# Predict impact on a hypothetical new trend
new_data = pd.DataFrame({
    'follower_count': [11000],
    'follower_ratio': [20],
    'sentiment_score': [0.8],
    'verified': [1]
})

predicted_engagement = model.predict(new_data)[0]
print(f"Predicted Engagement for new trend: {predicted_engagement}")