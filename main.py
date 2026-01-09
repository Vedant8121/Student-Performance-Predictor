from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import pickle
import numpy as np
import os

app = FastAPI()

# 1. Load the Model
model_path = "D:\\ML_Project\\StudentPerformanceApp\\Save_Model\\student_performance.pkl"
if os.path.exists(model_path):
    with open(model_path, "rb") as f:
        model = pickle.load(f)
else:
    print("Error: model.pkl not found!")

# 2. Define Input Data Structure (Only 2 features now)
class StudentData(BaseModel):
    hours_studied: float
    previous_scores: float

# 3. API Endpoint to Predict
@app.post("/predict")
def predict_score(data: StudentData):
    # Prepare features for the model
    features = np.array([[
        data.hours_studied,
        data.previous_scores
    ]])
    
    prediction = model.predict(features)
    
    return {"prediction": round(prediction[0], 2)}

# 4. Mount Static Files
app.mount("/", StaticFiles(directory="static", html=True), name="static")