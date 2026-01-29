import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import pickle
import os

def train():
    # Load data
    if not os.path.exists('ml/career_data.csv'):
        print("Data file not found. Run generate_data.py first.")
        return

    df = pd.read_csv('ml/career_data.csv')
    
    # Preprocessing
    le_interest = LabelEncoder()
    df['interest_encoded'] = le_interest.fit_transform(df['interest'])
    
    X = df[['math_score', 'science_score', 'aptitude_score', 'coding_score', 'communication_score', 'interest_encoded']]
    y = df['career']
    
    # Train test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Model
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    print(f"Model Accuracy: {model.score(X_test, y_test)}")
    
    # Save artifacts
    artifacts = {
        'model': model,
        'le_interest': le_interest
    }
    
    with open('ml/career_model.pkl', 'wb') as f:
        pickle.dump(artifacts, f)
    
    print("Model saved to ml/career_model.pkl")

if __name__ == "__main__":
    train()
