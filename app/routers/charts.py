from fastapi import APIRouter
from sqlalchemy import text
from app.db.database import engine
from fastapi.responses import StreamingResponse
from app.utils import charts
import pandas as pd

router = APIRouter()

@router.get("/chart/top-medications")
def chart_top_medications():
    query = """
    SELECT Medication, COUNT(*) as count
    FROM patients
    GROUP BY Medication
    ORDER BY count DESC
    LIMIT 10
    """
    df = pd.read_sql(query, engine)
    buf = charts.plot_top_medications(df)
    return StreamingResponse(buf, media_type="image/png")

@router.get("/chart/billing-stats")
def chart_billing_stats():
    query = """
    SELECT "Medical Condition", AVG("Billing Amount") as avg_billing
    FROM patients
    GROUP BY "Medical Condition"
    ORDER BY avg_billing DESC
    LIMIT 10
    """
    df = pd.read_sql(query, engine)
    buf = charts.plot_billing_stats(df)
    return StreamingResponse(buf, media_type="image/png")