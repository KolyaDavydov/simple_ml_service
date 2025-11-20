from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import pandas as pd
import uvicorn

MODEL_PATH = '/app/models/model.pkl'

# Загрузка модели из файла
try:
    with open(MODEL_PATH, 'rb') as f:
        model = pickle.load(f)
    print('Модель загруженна')
except Exception as e:
    print(f'Ошибка загрузки модели {e}')
    model = None

# Создание FastAPI приложения
app = FastAPI(
    title="Heart Disease Prediction API",
    description="API для предсказания сердечных заболеваний",
    version="1.0.0"
)

# Модель для входных данных
class HeartDiseaseFeatures(BaseModel):
    age: float
    sex: float
    cp: float
    trestbps: float
    chol: float
    fbs: float
    restecg: float
    thalach: float
    exang: float
    oldpeak: float
    slope: float
    ca: float
    thal: float

@app.get('/')
async def root():
    return {
        "message": "API прогнозирования сердечных заболеваний", 
        "status": "active",
        "model_loaded": model is not None
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "model_loaded": model is not None}


@app.post('/predict')
def make_predict(features: HeartDiseaseFeatures) -> dict:
    data = pd.DataFrame([features.model_dump()])
    print(data)
    prediction = model.predict(data)[0]
    print(prediction)
    class_description = "Заболевание сердца" if prediction == 1 else "Здоров"
    return {'prediction':class_description}

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=7999)