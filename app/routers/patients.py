from fastapi import APIRouter
from sqlalchemy import text
from app.db.database import engine

router = APIRouter()

@router.get("/patients")
def get_patients(limit: int = 50):
    with engine.connect() as conn:
        result = conn.execute(text(f"SELECT * FROM patients LIMIT {limit}"))
        return [dict(row._mapping) for row in result]

@router.get("/age-by-medication")
def age_by_medication():
    query = """
    SELECT Medication, age_group, COUNT(*) as count
    FROM patients
    GROUP BY Medication, age_group
    """
    with engine.connect() as conn:
        result = conn.execute(text(query))
        return [dict(row._mapping) for row in result]