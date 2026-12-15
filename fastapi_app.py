
import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

category_model = None
priority_model = None


@app.on_event("startup")
def load_models():

    global category_model
    global priority_model

    category_model = joblib.load("models/category_model.joblib")
    priority_model = joblib.load("models/priority_model.joblib")


class Ticket(BaseModel):
    text: str = Field(min_length=1)


@app.get("/health")
def health():

    return {"status": "healthy"}


@app.post("/predict")
def predict(ticket: Ticket):

    text = ticket.text

    category = category_model.predict([text])[0]
    priority = priority_model.predict([text])[0]

    category_probability = category_model.predict_proba([text])[0].max()
    priority_probability = priority_model.predict_proba([text])[0].max()

    confidence = (category_probability + priority_probability) / 2

    return {
        "category": category,
        "priority": priority,
        "confidence": round(float(confidence), 2)
    }
