import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

class DietModel:
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()

    def load_data(self, file_path='data/microbiome_data.csv'):
        data = pd.read_csv(file_path)
        X = data.drop(columns=['diet_recommendation'])
        y = data['diet_recommendation']
        return train_test_split(X, y, test_size=0.2, random_state=42)

    def preprocess_data(self, X):
        return self.scaler.fit_transform(X)

    def train_model(self, X_train, y_train):
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.model.fit(X_train, y_train)

    def evaluate_model(self, X_test, y_test):
        y_pred = self.model.predict(X_test)
        print(f'Accuracy: {accuracy_score(y_test, y_pred)}')
        print(classification_report(y_test, y_pred))

    def predict_diet(self, new_data):
        new_data_scaled = self.preprocess_data(new_data)
        return self.model.predict(new_data_scaled)

# Example usage:
if __name__ == "__main__":
    model = DietModel()
    X_train, X_test, y_train, y_test = model.load_data()
    model.train_model(X_train, y_train)
    model.evaluate_model(X_test, y_test)