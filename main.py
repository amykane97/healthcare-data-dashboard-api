from fastapi import FastAPI
from sqlalchemy import text
from app.db.database import engine

app = FastAPI(title="Healthcare Data Dashboard API")

@app.get("/")
def home():
    return {"message": "Healthcare Data API is running"}

# Get all patients
@app.get("/patients")
def get_patients(limit: int = 50):
    with engine.connect() as conn:
        result = conn.execute(text(f"SELECT * FROM patients LIMIT {limit}"))
        rows = [dict(row._mapping) for row in result]
    return rows

# Age distribution by medication
@app.get("/age-by-medication")
def age_by_medication():
    query = """
    SELECT Medication, age_group, COUNT(*) as count
    FROM patients
    GROUP BY Medication, age_group
    """
    with engine.connect() as conn:
        result = conn.execute(text(query))
        rows = [dict(row._mapping) for row in result]
    return rows

# Gender distribution per hospital
@app.get("/gender-by-hospital")
def gender_by_hospital():
    query = """
    SELECT Hospital, Gender, COUNT(*) as count
    FROM patients
    GROUP BY Hospital, Gender
    """
    with engine.connect() as conn:
        result = conn.execute(text(query))
        rows = [dict(row._mapping) for row in result]
    return rows