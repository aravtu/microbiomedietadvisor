import unittest
from models.diet_model import DietModel

class TestDietModel(unittest.TestCase):

    def setUp(self):
        self.model = DietModel()

    def test_predict_diet(self):
        # Sample microbiome data (features)
        sample_data = {
            'feature1': 0.5,
            'feature2': 0.3,
            'feature3': 0.8
        }
        
        # Expected diet recommendation
        expected_recommendation = "High protein diet"
        
        # Get the predicted diet recommendation
        prediction = self.model.predict_diet(sample_data)
        
        # Check if the prediction matches the expected recommendation
        self.assertEqual(prediction, expected_recommendation)

if __name__ == '__main__':
    unittest.main()