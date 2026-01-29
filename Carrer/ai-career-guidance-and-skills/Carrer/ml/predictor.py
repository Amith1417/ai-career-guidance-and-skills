import pickle
import numpy as np
import os

class CareerPredictor:
    def __init__(self, model_path='ml/career_model.pkl'):
        self.model = None
        self.le_interest = None
        self.load_model(model_path)

    def load_model(self, model_path):
        if os.path.exists(model_path):
            with open(model_path, 'rb') as f:
                artifacts = pickle.load(f)
                self.model = artifacts['model']
                self.le_interest = artifacts['le_interest']
        else:
            print("Model not found!")

    def predict(self, math, science, aptitude, coding, communication, interest):
        if not self.model:
            return "Model not loaded"
            
        try:
            interest_encoded = self.le_interest.transform([interest])[0]
        except ValueError:
            # Handle unseen interest label
            interest_encoded = 0 # Default fallback
            
        features = np.array([[math, science, aptitude, coding, communication, interest_encoded]])
        prediction = self.model.predict(features)[0]
        probs = self.model.predict_proba(features)[0]
        confidence = np.max(probs) * 100
        
        return prediction, confidence

# Singleton instance
predictor = CareerPredictor()
