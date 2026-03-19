from fastapi import FastAPI
import pandas as pd
from schema import Data
import joblib
app=FastAPI()
model=joblib.load("customer_seg.pkl")

@app.get("/")
def home():
    return {"message":"customer segmentation project"}

@app.post("/predict")
def predict(data:Data):
    feature=list(data.dict().values())
    prediction = model.predict([feature])
    return {"cluster":int(prediction[0])}