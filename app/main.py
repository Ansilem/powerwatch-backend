from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.services.predictor import PredictorService
from app.routers import news

app = FastAPI()

# Allow your React frontend to talk to this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def read_root():
    return {"message": "PowerWatchZW API is Online"}


predictor = PredictorService()

@app.get("/api/predict")
async def get_prediction(city: str = "Harare"):
    # We use some default weather/month values for now
    # In a real app, you could fetch these from a Weather API
    stage = predictor.predict(
        city=city, 
        month=6, 
        temp=22.0, 
        rainfall=0.0, 
        maintenance=100
    )
    
    return {
        "city": city,
        "predicted_stage": stage,
        "status": "Success"
    }

app.include_router(news.router, prefix="/api")
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)