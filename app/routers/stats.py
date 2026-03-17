from fastapi import APIRouter
from sqlalchemy import text
from app.db.database import engine

router = APIRouter()

@router.get("/top-medications")
def top_medications(limit: int = 10):
    query = f"""
    SELECT Medication, COUNT(*) as count
    FROM patients
    GROUP BY Medication
    ORDER BY count DESC
    LIMIT {limit}
    """
    with engine.connect() as conn:
        result = conn.execute(text(query))
        return [dict(row._mapping) for row in result]

@router.get("/top-conditions")
def top_conditions(limit: int = 10):
    query = f"""
    SELECT "Medical Condition", COUNT(*) as count
    FROM patients
    GROUP BY "Medical Condition"
    ORDER BY count DESC
    LIMIT {limit}
    """
    with engine.connect() as conn:
        result = conn.execute(text(query))
        return [dict(row._mapping) for row in result]

@router.get("/billing-stats")
def billing_stats():
    query = """
    SELECT "Medical Condition", 
           COUNT(*) as patient_count, 
           AVG("Billing Amount") as avg_billing, 
           SUM("Billing Amount") as total_billing
    FROM patients
    GROUP BY "Medical Condition"
    ORDER BY total_billing DESC
    """
    with engine.connect() as conn:
        result = conn.execute(text(query))
        return [dict(row._mapping) for row in result]