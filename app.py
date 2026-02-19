from flask import Flask, request, jsonify
from sklearn.ensemble import RandomForestClassifier
import numpy as np

app = Flask(__name__)

# Train the model inline (no .pkl file needed)
model = RandomForestClassifier(n_estimators=100, random_state=42)

# Generate sample training data
np.random.seed(42)
X_train = np.random.rand(200, 20)  # 200 samples, 20 features (microbiome markers)
y_train = np.random.randint(0, 3, 200)  # 3 diet recommendations (0, 1, 2)

# Train the model
model.fit(X_train, y_train)

@app.route('/', methods=['GET'])
def index():
    return jsonify({'status': 'MicrobiomeDietAdvisor API running'})

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        features = data.get('features')
        
        if not features or len(features) != 20:
            return jsonify({'error': 'Expected 20 features'}), 400
        
        # Make prediction using the trained model
        features_array = np.array([features])
        prediction = model.predict(features_array)[0]
        probabilities = model.predict_proba(features_array)[0]
        
        diet_names = ['High Fiber', 'Balanced', 'Low FODMAP']
        
        return jsonify({
            'recommendation': diet_names[int(prediction)],
            'confidence': float(probabilities[int(prediction)]),
            'probabilities': {
                'high_fiber': float(probabilities[0]),
                'balanced': float(probabilities[1]),
                'low_fodmap': float(probabilities[2])
            }
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
