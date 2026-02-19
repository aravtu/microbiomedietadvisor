from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

# Load the trained model
model = joblib.load('microbiome_diet_model.pkl')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    features = data['features']
    
    # Make prediction using the loaded model
    prediction = model.predict([features])
    
    return jsonify({'recommendation': prediction[0]})

if __name__ == '__main__':
    app.run(debug=True)