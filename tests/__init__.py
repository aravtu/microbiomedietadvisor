import unittest
from app import create_app, db
from models.diet_model import DietModel

class MicrobiomeDietAdvisorTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app('testing')
        self.app_context = self.app.app_context()
        self.app_context.push()
        db.create_all()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_diet_model_prediction(self):
        # Load test data
        test_data = {
            'feature1': 0.5,
            'feature2': 0.3,
            'feature3': 0.8
        }

        # Create an instance of the DietModel
        diet_model = DietModel()

        # Make a prediction
        prediction = diet_model.predict(test_data)

        # Assert that the prediction is not None and has the expected type
        self.assertIsNotNone(prediction)
        self.assertIsInstance(prediction, str)

if __name__ == '__main__':
    unittest.main()