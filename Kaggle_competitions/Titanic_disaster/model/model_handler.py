import joblib
import pandas as pd
from pathlib import Path

class TitanicPredictor:
    def __init__(self, model_path: str):
        # We load the model once when the class is initialized
        self.model = joblib.load(Path(model_path))

    def predict(self, data: dict):
        # Convert the incoming dictionary (from Pydantic) to a DataFrame
        input_df = pd.DataFrame([data])
        
        # Get the 0/1 prediction
        prediction = self.model.predict(input_df)[0]
        
        # Get the probability scores
        probabilities = self.model.predict_proba(input_df)[0]
        
        return {
            "survived": bool(prediction),
            "status": "Survived" if prediction == 1 else "Died",
            "confidence": round(float(max(probabilities)), 4)
        }