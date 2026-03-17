from fastapi import APIRouter
from sqlalchemy import text
from app.db.database import engine

router = APIRouter()

@router.get("/gender-by-hospital")
def gender_by_hospital():
    query = """
    SELECT Hospital, Gender, COUNT(*) as count
    FROM patients
    GROUP BY Hospital, Gender
    """
    with engine.connect() as conn:
        result = conn.execute(text(query))
        return [dict(row._mapping) for row in result]