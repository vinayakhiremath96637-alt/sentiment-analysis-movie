import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

def train_sentiment_model():
    """
    Train a sentiment analysis model using the IMDb dataset
    """
    print("🚀 Starting sentiment analysis model training...")
    
    # Check if dataset exists
    dataset_path = "data/IMDB Dataset.csv"
    if not os.path.exists(dataset_path):
        print(f"❌ Dataset not found at {dataset_path}")
        print("📥 Please download the IMDb dataset from:")
        print("🔗 https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews")
        print("📁 Place the 'IMDB Dataset.csv' file in the 'data/' folder")
        return False
    
    try:
        # Load dataset
        print("📖 Loading dataset...")
        df = pd.read_csv(dataset_path)
        print(f"✅ Loaded {len(df)} reviews")
        
        # Convert sentiments to binary
        print("🔄 Converting sentiments to binary...")
        df['sentiment'] = df['sentiment'].map({'positive': 1, 'negative': 0})
        
        # Split the data
        print("✂️ Splitting data into train/test sets...")
        X_train, X_test, y_train, y_test = train_test_split(
            df['review'], df['sentiment'], 
            test_size=0.2, random_state=42
        )
        
        # Vectorize text
        print("🔤 Creating TF-IDF vectorizer...")
        vectorizer = TfidfVectorizer(
            stop_words='english', 
            max_features=5000,
            ngram_range=(1, 2)
        )
        
        print("📊 Vectorizing training data...")
        X_train_vec = vectorizer.fit_transform(X_train)
        X_test_vec = vectorizer.transform(X_test)
        
        # Train model
        print("🧠 Training Logistic Regression model...")
        model = LogisticRegression(random_state=42, max_iter=1000)
        model.fit(X_train_vec, y_train)
        
        # Evaluate model
        print("📈 Evaluating model performance...")
        y_pred = model.predict(X_test_vec)
        accuracy = accuracy_score(y_test, y_pred)
        
        print(f"✅ Model accuracy: {accuracy:.4f}")
        print("\n📊 Classification Report:")
        print(classification_report(y_test, y_pred, target_names=['Negative', 'Positive']))
        
        # Create models directory if it doesn't exist
        os.makedirs("models", exist_ok=True)
        
        # Save model and vectorizer
        print("💾 Saving model and vectorizer...")
        joblib.dump(model, "models/sentiment_model.pkl")
        joblib.dump(vectorizer, "models/vectorizer.pkl")
        
        print("🎉 Model training completed successfully!")
        print("📁 Model files saved in 'models/' directory:")
        print("   - sentiment_model.pkl")
        print("   - vectorizer.pkl")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during training: {str(e)}")
        return False

if __name__ == "__main__":
    train_sentiment_model() 