from fastapi import FastAPI, HTTPException
import sys

# 1. Import your custom tools from your transformers.py file
from model.transformer import FeatureDropper, DeckExtractor, calculate_family_size

# 2. Aggressively inject them into the system's __main__ module.
# This forces the classes into memory so they survive Uvicorn's worker processes!
setattr(sys.modules['__main__'], 'FeatureDropper', FeatureDropper)
setattr(sys.modules['__main__'], 'DeckExtractor', DeckExtractor)
setattr(sys.modules['__main__'], 'calculate_family_size', calculate_family_size)

# 3. NOW it is safe to import your handler and Pydantic schema
# (Make sure these import paths match your actual file names!)
from model.model_handler import TitanicPredictor
from schema.user_input import UserInput 

# 4. Start the app and load the model
app = FastAPI(title="Titanic Survival Predictor")
predictor = TitanicPredictor(model_path="model/titanic_survival.pkl")

@app.get("/")
def read_root():
    return {"message": "Titanic API is Online"}

@app.post("/predict")
async def get_prediction(user_data: UserInput):
    try:
        result = predictor.predict(user_data.model_dump())
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))