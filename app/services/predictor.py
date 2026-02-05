import pickle
import os

class PredictorService:
    def __init__(self):
        # Path to the model we just created in Phase 1
        model_path = os.path.join(os.path.dirname(__file__), "..", "ml", "saved_model.pkl")
        with open(model_path, "rb") as f:
            data = pickle.load(f)
            self.model = data['model']
            self.le_city = data['le_city']
            self.le_season = data['le_season']

    def predict(self, city, month, temp, rainfall, maintenance):
        city_encoded = self.le_city.transform([city])[0]
        # Map season based on month for simplicity
        season = "Winter" if month in [5,6,7,8] else "Summer"
        season_encoded = self.le_season.transform([season])[0]
        
        prediction = self.model.predict([[city_encoded, month, temp, rainfall, season_encoded, maintenance]])
        return int(prediction[0])