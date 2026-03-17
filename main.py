from fastapi import FastAPI
from app.routers import patients, stats, demographics, charts  # add charts

app = FastAPI(title="Healthcare Data Dashboard API")

app.include_router(patients.router)
app.include_router(stats.router)
app.include_router(demographics.router)
app.include_router(charts.router)  # new charts endpoints

@app.get("/")
def home():
    return {"message": "Healthcare Data API is running"}