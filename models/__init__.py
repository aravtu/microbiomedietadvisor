from flask_sqlalchemy import SQLAlchemy
from sklearn.externals import joblib

db = SQLAlchemy()

def load_model(model_path):
    return joblib.load(model_path)

# Example usage in a model class
class DietRecommendationModel:
    def __init__(self, model_path):
        self.model = load_model(model_path)

    def predict(self, microbiome_data):
        return self.model.predict(microbiome_data)