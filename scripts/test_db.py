from app.db.database import engine
from sqlalchemy import text

with engine.connect() as conn:
    result = conn.execute(text("SELECT * FROM patients LIMIT 5"))
    for row in result:
        print(row)