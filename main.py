from fastapi import FastAPI 
from pydantic import BaseModel
import joblib 
import os  # ✅ fix: missing import

app = FastAPI()

model_path = os.path.join(os.path.dirname(__file__), "model.pkl")
model = joblib.load(model_path)

class InputData(BaseModel):
    marks: list[float]

@app.post("/predict")
def predict(data: InputData):  # ✅ fix: correct variable name
    prediction = model.predict([data.marks])
    return {"prediction": int(prediction[0])}
